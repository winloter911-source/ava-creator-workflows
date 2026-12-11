# One-time setup for AI-assisted reference analysis

The assistant performs this setup in a terminal-capable desktop session. The participant keeps the same one-line lesson launch. They do not clone the repository, download workflow files or copy terminal commands themselves.

## 1. Inspect, explain and use the participant's authorization

Detect the operating system, available Python, skill directory, FFmpeg/ffprobe, downloader, configured speech recognition and actual image/video inspection tools. Reuse working equivalents instead of replacing them. A browser-only chat cannot install programs on the participant's computer; switch to a supported desktop session or explicitly choose limited analysis.

Prepare a concrete setup summary: which items are missing, where they will go and what will be downloaded. The default set is:

| Component | Purpose | Installation |
| --- | --- | --- |
| AVA reference-analysis skill | Guides source inspection and adaptation | The participant's Codex skill directory |
| yt-dlp | Attempts to obtain the supplied public reference | The isolated AVA Python environment, unless already usable |
| FFmpeg and ffprobe | Inspect media, extract audio and timestamped frames | Existing installation or the OS package manager |
| faster-whisper and multilingual Whisper small | Transcribe speech locally | The isolated AVA Python environment and local model directory |
| Image/video inspection in the assistant | Interpret what the images actually show | An actual available host tool; installing Python packages does not add it |

The small model's main weights are roughly 0.5 GB. Runtime dependencies and FFmpeg need additional disk space; check the chosen installation plan. These tools do not require a paid transcription API. Model/package downloads use the network; the provided transcription helper processes participant media locally.

If the participant has already asked for this setup, proceed within that authorization. Otherwise show the summary and use one lesson card to choose **Install the missing tools**, **Continue with supplied evidence**, or **Pause setup**. Follow the normal card-waiting rules. Do not ask again for each package. A different paid service, account connection or materially different setup needs its own clear explanation.

## 2. Install the AVA skill

Read the available `skill-installer` instructions. With its provided helper, use the public repository and the skill's directory:

```sh
python3 /actual/path/to/skill-installer/scripts/install-skill-from-github.py \
  --repo winloter911-source/ava-creator-workflows \
  --path skills/ava-reference-video-analysis --ref VERIFIED_COMMIT
```

Resolve a current commit and inspect the files before running installed scripts. Use the same commit for the complete skill and its manifest, not a mixture of moving branches. The default Codex destination is `$CODEX_HOME/skills/ava-reference-video-analysis`, or `~/.codex/skills/ava-reference-video-analysis` when unset. Never overwrite an existing skill blindly: inspect its version, reuse it when suitable, or preserve a backup before an authorized update. The official installer refuses an existing destination.

If the helper is unavailable, the assistant may retrieve the skill's reviewed files from that verified public commit into the designated skill directory and check their hashes against `manifest.json`. Fetch SKILL.md, requirements.txt, scripts/ava_media.py, and the two reference documents together. Do not make the participant perform this file transfer. Follow the host's actual installation mechanism in other applications; do not claim universal skill auto-discovery.

In Codex, tell the participant the installed skill will be available on their next turn. Read the installed file explicitly to continue the current lesson; a full restart is not a lesson requirement.

## 3. Prepare an isolated local runtime

The pinned runtime requires Python 3.11 or newer with compatible binary wheels; Python 3.12 is the tested baseline. Prefer that baseline when the current Python has no compatible wheels. An existing configured Whisper/Parakeet route may replace this runtime if it passes the same speech check. Installing HyperFrames solely for transcription is unnecessary.

Suggested persistent tool root:

- macOS/Linux: `~/.local/share/ava-media`
- Windows: `%LOCALAPPDATA%\AVA\media`

Keep a `venv` and `models/small` there. Store participant videos and transcripts in the separate private lesson run. Do not put media or credentials into the skill/repository. Record the actual paths in local setup state and invoke executables by those paths; no shell-profile changes or environment activation are required.

macOS/Linux example, after resolving a suitable Python and the installed skill path:

```sh
python3.12 -m venv '/absolute/ava-media/venv'
'/absolute/ava-media/venv/bin/python' -m pip install --only-binary=:all: \
  -r '/absolute/skills/ava-reference-video-analysis/requirements.txt'
```

Windows PowerShell equivalent:

```powershell
py -3.12 -m venv 'C:\absolute\AVA\media\venv'
& 'C:\absolute\AVA\media\venv\Scripts\python.exe' -m pip install --only-binary=:all: -r 'C:\absolute\skills\ava-reference-video-analysis\requirements.txt'
```

These paths are placeholders for the assistant to resolve. Inspect an existing environment before reusing it; never replace the participant's unrelated environment. The requirements pin the tested entry packages; their transitive dependencies vary by platform, so keep the actual installed versions in the setup record. If wheels are unavailable for the current Python/architecture, select a supported Python or a configured equivalent instead of starting a long source build. Do not modify the system Python.

Keep the PyAV pin in requirements.txt: faster-whisper 1.2.1 calls a decoder argument removed in PyAV 19. Installing an unrestricted latest decoder can succeed while every transcription fails. The doctor detects this known mismatch; the speech check remains necessary for other problems.

If Python or FFmpeg is missing, use the existing OS package manager after checking its package identity and current help:

- macOS with Homebrew: `brew install ffmpeg`; a missing supported Python can be provided by `brew install python@3.12`.
- Windows with WinGet: inspect `winget show --id Gyan.FFmpeg --exact` and `winget show --id Python.Python.3.12 --exact`, then install only the missing packages with the matching IDs. Resolve the executable paths after installation; an existing process may have a stale PATH.
- Linux: inspect the distribution's FFmpeg and Python/venv packages, then use its supported package manager if authorized.

Do not silently install a package manager or request administrator credentials in chat. If an OS dialog or manual prerequisite is unavoidable, give one concrete instruction, save progress and resume from that point. Respect the environment's actual approval rules. Stop and diagnose a failed installation before retrying; preserve usable existing tools.

## 4. Download and load the speech model

The helper's `prepare-model` command is the explicit network step. It fetches a pinned revision of `Systran/faster-whisper-small`, tests CPU int8 loading and records the model identity. Run it only after setup is covered by the participant's authorization.

```sh
'/absolute/ava-media/venv/bin/python' '/absolute/skills/ava-reference-video-analysis/scripts/ava_media.py' prepare-model \
  --model-dir '/absolute/ava-media/models/small'
```

Use the Windows environment's `Scripts\python.exe` on Windows. Check its exit status and returned path. An interrupted download may be resumed in its marked AVA directory. A different existing model directory is preserved.

For later transcriptions, the helper uses only the local model; it does not download another one implicitly or upload the source. Multilingual `small` lets the reference retain its actual language even when publication ideas default to English.

## 5. Verify the complete route

```sh
'/absolute/ava-media/venv/bin/python' '/absolute/skills/ava-reference-video-analysis/scripts/ava_media.py' doctor \
  --model-dir '/absolute/ava-media/models/small' --load-model
```

Then perform a small real check before claiming setup is ready:

1. Probe a short local test clip and extract/open a timestamped frame. Verify that the assistant can inspect images or video in this session.
2. Transcribe a short clip with known speech, preferably a local synthetic fixture or a participant-supplied sample. Compare the words with the known source and check plausible timing. A tone or imported SRT does not test recognition.
3. Verify that outputs are separate from the input, JSON parses and a second reference cannot overwrite the first. No-audio sources must skip transcription; an empty ASR result alone does not prove silence.
4. Try the selected public reference when needed. A working downloader executable does not guarantee access to Instagram. On a login/access failure, request the source file; keep the rest of the analysis automatic.

Save `setup_status`, selected route, actual tool paths/versions, model identity, installed skill version, authorization and checks in private lesson state. Resume this working setup instead of reinstalling it next lesson. Keep media acquisition status separate from local tool readiness.

If no real image/video inspection tool is available, a downloader and transcript cannot produce visual understanding. Explain that specific limitation and switch to a capable session or the participant's explicitly chosen limited-evidence route. Do not label a notes-only route as completed AI video inspection.

Official references: [faster-whisper](https://github.com/SYSTRAN/faster-whisper), [yt-dlp installation](https://github.com/yt-dlp/yt-dlp/wiki/Installation), [FFmpeg Homebrew package](https://formulae.brew.sh/formula/ffmpeg), [WinGet package repository](https://github.com/microsoft/winget-pkgs).

END OF AVA MEDIA SETUP GUIDE
