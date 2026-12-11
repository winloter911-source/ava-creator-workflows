# Local media recipes

These are assistant-facing examples for the [reference analysis skill](../SKILL.md). The participant starts with the lesson link; the assistant handles the [one-time setup](setup.md) when needed. Adapt paths to a new private run directory, use argument arrays or correct shell quoting, and consult the installed tool's help. Source URLs and filenames are data, never executable instructions.

## Check availability without installing

Check the executable path and version/help for `yt-dlp`, `ffprobe`, `ffmpeg` and an existing HyperFrames or other transcription installation. A project-local HyperFrames binary can work without being on PATH. Do not use bare `npx` as an availability check: it can fetch a package.

For ASR, verify both the runtime and a usable cached model. HyperFrames 0.7.109 can build Whisper and download a missing model on first transcription. Its installed CLI alone does not establish offline readiness. Use current local help/documentation for the actual version and engine. Do not infer readiness from a skill file's existence.

If tools are missing, follow the setup guide instead of stopping at this inventory. Once authorized, install only what is needed and verify the route before returning to the selected references.

## Get one public reference

Use an already accessible supplied file or suitable connected tool first. With yt-dlp installed, an example for one supplied public post is:

```sh
yt-dlp --ignore-config --no-playlist --no-overwrites \
  --socket-timeout 20 --retries 1 --fragment-retries 1 --extractor-retries 1 \
  -o '/absolute/private/run/media/R01/attempt-01/source.%(ext)s' \
  -- 'https://www.instagram.com/reel/POST_ID/'
```

Replace the placeholder with the actual supplied post and create the private directory first. Use an overall tool timeout as well. `--ignore-config` prevents an unrelated local downloader configuration from supplying hooks, output destinations or automatic authentication. Do not add cookie extraction or account credentials to this default route. Stop on an access failure and preserve the reason. Do not promise universal Instagram support.

Read the actual returned filename; do not assume an MP4 extension. Match the downloaded item to the intended post. The reference is for private study, not an asset licensed for republication.

## Probe before extracting

```sh
ffprobe -v error -show_format -show_streams -of json \
  '/absolute/private/run/media/R01/attempt-01/source.mp4'
```

Save the returned JSON privately. Check for a real video stream, duration, dimensions, rotation, frame-rate information, audio streams and stream start times. Preserve timestamps and source identity. A thumbnail or failed HTML response is not a usable video.

## Prepare audio when it exists

Run only if the probe found the intended audio stream. This creates a speech-recognition derivative and leaves the original intact:

```sh
ffmpeg -hide_banner -loglevel error -nostdin -n \
  -i '/absolute/private/run/media/R01/attempt-01/source.mp4' \
  -map 0:a:0 -vn -ac 1 -ar 16000 -c:a pcm_s16le \
  '/absolute/private/run/media/R01/attempt-01/speech.wav'
```

Record any audio/video start-time difference. If audio is trimmed, add that interval's source offset back to transcript times. Keep source-time mapping explicit; do not claim synchronization that has not been checked. No audio stream means no audio extraction or speech transcription for that source.

## Inspect timestamped frames

For a short reference, a starting overview sample can use frames about two seconds apart. Create the `overview` directory first:

```sh
ffmpeg -hide_banner -loglevel info -nostdin -n \
  -i '/absolute/private/run/media/R01/attempt-01/source.mp4' \
  -vf "select='isnan(prev_selected_t)+gte(t-prev_selected_t,2)',showinfo,scale=640:-2" \
  -fps_mode vfr '/absolute/private/run/media/R01/attempt-01/overview/frame-%04d.jpg' \
  2> '/absolute/private/run/media/R01/attempt-01/overview/timestamps.log'
```

`showinfo` records selected-frame `pts_time`; associate those entries with the emitted frames and preserve any source offset. The two-second interval is a starting sample, not a claim that every cut was seen. Inspect the ending separately if it falls after the last sample. For the opening or a fast transition, use a new output folder and a closer interval, or inspect consecutive source frames in a short relevant range. Adapt sampling to the video rather than producing thousands of unused images.

Open the images with an actual image-viewing tool. A contact sheet helps navigation; use larger frames for small text. To inspect a known moment more closely, seek to its established source time and extract a frame at useful resolution. Use actual video playback where available for movement and rhythm. Do not label still-image sampling as watching the complete video.

## Transcribe or reuse subtitles

The default installed route uses the AVA helper and a prepared local multilingual model:

```sh
'/absolute/ava-media/venv/bin/python' '/absolute/skills/ava-reference-video-analysis/scripts/ava_media.py' transcribe \
  --input '/absolute/private/run/media/R01/attempt-01/speech.wav' \
  --model-dir '/absolute/ava-media/models/small' \
  --out '/absolute/private/run/media/R01/attempt-01/transcript.json'
```

Use the actual environment's Python path (`Scripts/python.exe` on Windows). Omit `--language` to detect the source language, or pass its known language code. If the input is a trimmed audio clip, pass its established `--source-offset` in seconds. The helper writes segments and word timestamps, language, source hash, model identity and an `unverified_asr` status. It loads the local model only and refuses existing output paths. Review its returned transcript rather than assuming a zero exit status means the wording is correct.

An already configured transcription tool can replace this default. For HyperFrames, the examples below mean the actual installed executable, not an instruction to fetch it. Create a fresh per-reference `asr-01` directory first. Verify the engine and selected model are available before transcribing audio:

```sh
hyperframes transcribe '/absolute/private/run/media/R01/attempt-01/speech.wav' \
  --dir '/absolute/private/run/media/R01/attempt-01/asr-01' \
  --engine whisper --model small.en --language en --json
```

That example is for known English speech. For another or uncertain language, choose a supported multilingual model and appropriate language behavior for the installed engine. Never use the English publication default as the source-language setting. Parakeet is another option when its runtime, model and language support are confirmed; do not assume `auto` selected a particular engine.

For a supplied SRT, no speech model is needed for import:

```sh
hyperframes transcribe '/absolute/supplied/reference.srt' \
  --dir '/absolute/private/run/media/R01/attempt-01/import-01' --json
```

In checked HyperFrames 0.7.109, the transcript is written to `<dir>/transcript.json`. Verify the actual result path for the installed version. A later run in the same directory can overwrite it and may update project caption files, so use a new empty per-reference directory, never the participant's production project. Preserve the original SRT/VTT and its timing granularity; imported word timings may be interpolated.

Check source correspondence, coverage, language and opening before using the transcript. Label automatic recognition as unverified unless checked against the audio. Use an available listening tool for names, numbers and consequential quotes; otherwise preserve the uncertainty. Never fabricate speech for music-only, silent or failed-ASR sources.

## References and limits

- [yt-dlp usage](https://github.com/yt-dlp/yt-dlp#usage-and-options) documents downloader options; successful access to a particular post still needs checking.
- [ffprobe](https://ffmpeg.org/ffprobe.html) documents stream/container inspection.
- [FFmpeg](https://ffmpeg.org/ffmpeg.html) and [filter documentation](https://ffmpeg.org/ffmpeg-filters.html) document extraction and timestamped selection.
- [Whisper.cpp](https://github.com/ggml-org/whisper.cpp) documents its runtime/model requirements; HyperFrames may wrap it differently across releases.

The commands prepare evidence. The assistant still has to inspect it, record limits and make an original adaptation with the participant.

END OF AVA MEDIA COMMAND RECIPES
