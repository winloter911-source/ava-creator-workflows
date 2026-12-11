#!/usr/bin/env python3
"""Check AVA's local media tools, prepare a model, or transcribe a local file."""

import argparse
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys


MODEL_ID = "Systran/faster-whisper-small"
MODEL_REVISION = "536b0662742c02347bc0e980a01041f333bce120"
MODEL_FILES = ("model.bin", "config.json", "tokenizer.json", "vocabulary.txt")


def tool_root():
    if os.name == "nt":
        return Path(os.environ.get("LOCALAPPDATA", str(Path.home() / "AppData/Local"))) / "AVA/media"
    return Path.home() / ".local/share/ava-media"


def emit(data):
    print(json.dumps(data, ensure_ascii=False, indent=2))


def find_tool(name):
    local = Path(sys.executable).parent / (name + (".exe" if os.name == "nt" else ""))
    return str(local) if local.is_file() else shutil.which(name)


def version_of(package):
    try:
        return importlib.metadata.version(package)
    except importlib.metadata.PackageNotFoundError:
        return None


def model_files_present(directory):
    return all((directory / name).is_file() and (directory / name).stat().st_size > 0 for name in MODEL_FILES)


def load_model(directory):
    if not model_files_present(directory):
        raise RuntimeError("Local model files are incomplete. Run prepare-model after setup is authorized.")
    # Inference must not silently fetch files or send participant audio anywhere.
    os.environ["HF_HUB_OFFLINE"] = "1"
    from faster_whisper import WhisperModel

    return WhisperModel(str(directory), device="cpu", compute_type="int8", local_files_only=True)


def doctor(args):
    commands = {}
    for name, flag in (("ffmpeg", "-version"), ("ffprobe", "-version"), ("yt-dlp", "--version")):
        executable = find_tool(name)
        item = {"path": executable, "usable": False}
        if executable:
            try:
                result = subprocess.run([executable, flag], capture_output=True, text=True, timeout=20)
                item["usable"] = result.returncode == 0
                item["version"] = (result.stdout or result.stderr).splitlines()[0]
            except (OSError, subprocess.SubprocessError, IndexError) as error:
                item["error"] = str(error)
        commands[name] = item
    packages = {name: version_of(name) for name in ("faster-whisper", "ctranslate2", "av", "yt-dlp")}
    compatibility_issues = []
    if packages["faster-whisper"] == "1.2.1" and packages["av"] and int(packages["av"].split(".")[0]) >= 19:
        compatibility_issues.append("faster-whisper 1.2.1 cannot decode with PyAV 19+. Install the skill's pinned requirements.")
    if packages["av"] == "18.1.0":
        compatibility_issues.append("PyAV 18.1.0 was withdrawn for an audio-decoding defect. Install the skill's pinned requirements.")
    present = model_files_present(args.model_dir)
    model = {"path": str(args.model_dir), "files_present": present, "load_test": "not_run"}
    if args.load_model:
        try:
            load_model(args.model_dir)
            model["load_test"] = "passed"
        except Exception as error:
            model["load_test"] = "failed"
            model["error"] = str(error)
    ready = all(item["usable"] for item in commands.values()) and all(packages.values()) and present and not compatibility_issues
    if args.load_model:
        ready = ready and model["load_test"] == "passed"
    emit({"status": "ready" if ready else "setup_needed", "python": sys.executable,
          "python_version": sys.version.split()[0], "tools": commands, "packages": packages, "compatibility_issues": compatibility_issues,
          "model": model, "visual_inspection": "Must be checked in the assistant's actual tools",
          "speech_test": "A short known-speech transcription is still required for a new setup"})
    return 0 if ready else 2


def prepare_model(args):
    from faster_whisper.utils import download_model

    marker = args.model_dir / "ava-model.json"
    if marker.exists():
        previous = json.loads(marker.read_text(encoding="utf-8"))
        if previous.get("repository") != MODEL_ID or previous.get("revision") != MODEL_REVISION:
            raise RuntimeError("This folder identifies a different model. Choose a new model directory.")
    elif args.model_dir.exists() and any(args.model_dir.iterdir()):
        # Resume only our explicitly marked download; never alter an unrelated model folder.
        pending = args.model_dir / "ava-download.json"
        if not pending.exists() or json.loads(pending.read_text()).get("revision") != MODEL_REVISION:
            raise RuntimeError("Model directory is not empty and is not an AVA download. Choose a new directory.")
    args.model_dir.mkdir(parents=True, exist_ok=True)
    pending = args.model_dir / "ava-download.json"
    pending.write_text(json.dumps({"repository": MODEL_ID, "revision": MODEL_REVISION}), encoding="utf-8")
    download_model(MODEL_ID, output_dir=str(args.model_dir), revision=MODEL_REVISION, use_auth_token=False)
    load_model(args.model_dir)
    metadata = {"repository": MODEL_ID, "revision": MODEL_REVISION,
                "prepared_at": datetime.now(timezone.utc).isoformat(),
                "files": {name: (args.model_dir / name).stat().st_size for name in MODEL_FILES}}
    marker.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    pending.unlink(missing_ok=True)
    emit({"status": "model_ready", "path": str(args.model_dir), **metadata})
    return 0


def transcribe(args):
    source = args.input.expanduser().resolve()
    output = args.out.expanduser().resolve()
    if not source.is_file():
        raise RuntimeError("Input must be an accessible local media file, not a URL or a missing attachment.")
    if output.exists():
        raise RuntimeError("Output already exists. Reuse the checked transcript or choose a new attempt path.")
    if not math.isfinite(args.source_offset) or args.source_offset < 0:
        raise RuntimeError("source-offset must be a finite, nonnegative number of seconds.")
    with source.open("rb") as handle:
        source_hash = hashlib.file_digest(handle, "sha256").hexdigest()
    model = load_model(args.model_dir)
    segments, info = model.transcribe(str(source), language=args.language, task="transcribe",
                                      beam_size=5, word_timestamps=True, vad_filter=True,
                                      condition_on_previous_text=False)
    rows = []
    for segment in segments:
        start, end = float(segment.start), float(segment.end)
        if not (math.isfinite(start) and math.isfinite(end) and 0 <= start <= end):
            raise RuntimeError("Recognition returned invalid timing; no transcript was saved.")
        words = [{"text": word.word, "start": word.start + args.source_offset,
                  "end": word.end + args.source_offset, "probability": word.probability}
                 for word in (segment.words or [])]
        rows.append({"start": start + args.source_offset, "end": end + args.source_offset,
                     "text": segment.text.strip(), "words": words})
    marker = args.model_dir / "ava-model.json"
    identity = json.loads(marker.read_text(encoding="utf-8")) if marker.is_file() else {"repository": "local_directory", "revision": None}
    result = {"schema_version": "ava.reference-transcript/1.0", "status": "transcribed" if rows else "no_speech_detected",
              "verification": "unverified_asr", "engine": "faster-whisper", "engine_version": version_of("faster-whisper"),
              "model": {"repository": identity.get("repository"), "revision": identity.get("revision")},
              "source_file": str(source), "source_sha256": source_hash,
              "language": info.language, "language_probability": info.language_probability,
              "input_duration_seconds": info.duration, "source_offset_seconds": args.source_offset,
              "timing_basis": "Estimated ASR times plus the supplied source offset",
              "text": " ".join(row["text"] for row in rows), "segments": rows,
              "limitations": ["Verify consequential wording against the source.",
                              "An empty recognition result does not prove silence or a missing audio stream."]}
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, ensure_ascii=False, indent=2, allow_nan=False)
        handle.write("\n")
    emit({"status": result["status"], "output": str(output), "language": info.language,
          "segments": len(rows), "verification": result["verification"]})
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("doctor", "prepare-model", "transcribe"):
        child = sub.add_parser(name)
        child.add_argument("--model-dir", type=Path, default=tool_root() / "models/small")
        if name == "doctor":
            child.add_argument("--load-model", action="store_true")
        if name == "transcribe":
            child.add_argument("--input", type=Path, required=True)
            child.add_argument("--out", type=Path, required=True)
            child.add_argument("--language", help="Actual source language; omit for automatic detection")
            child.add_argument("--source-offset", type=float, default=0.0)
    args = parser.parse_args()
    args.model_dir = args.model_dir.expanduser().resolve()
    try:
        return {"doctor": doctor, "prepare-model": prepare_model, "transcribe": transcribe}[args.command](args)
    except Exception as error:
        emit({"status": "error", "command": args.command, "message": str(error)})
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
