---
name: ava-reference-video-analysis
description: Inspect supplied short-form video references using accessible source files, frames and transcripts, then produce an evidence-based breakdown for original content adaptation. Use during AVA Lesson 4 or a requested reference analysis; this does not recreate or publish the source video.
---

# AVA reference video analysis

Version: 0.1.0.

Help the participant understand what a reference actually contains and what they can learn from it. Prepare the evidence with available tools, inspect it, and connect observations to the participant's stated reason for saving the reference. Downloading a file or generating a transcript is preparation, not a completed analysis.

Keep the lesson's confirmed scope, question-card behavior and output contract. This skill supplies the media procedure; it does not start a second interview, select a smaller collection or authorize publication. Use stable reference IDs and keep participant material private.

## Choose an available route

Check once for source-reading tools, a terminal, a video/image viewer, audio listening, FFmpeg/ffprobe, a supported downloader such as yt-dlp, and transcription. A registered skill, an installed CLI and an installed transcription model are different things. Check the actual command help and model availability before claiming a route is ready.

Use existing suitable tools. HyperFrames is optional: its `transcribe` command can use available local speech recognition, while FFmpeg can prepare evidence without a HyperFrames project. Existing `media-use` guidance can help when available. Do not invoke a video-reconstruction workflow, require HyperFrames Pro, create a render project or open a paid generation service for a reference breakdown.

Read [the command recipes](references/commands.md) when using local media tools. They are optional technical guidance, not another participant launch step. The lesson's workflow contains the essential procedure and remains usable if this supporting file cannot be retrieved.

Do not silently install packages or download an uncached model. If setup is needed, explain the missing capability and the practical alternatives; use existing authorization where it covers that setup. Do not make unrelated production tools a prerequisite. A connected transcription service may be used only within the participant's existing authorization for its cost and data transfer.

## Obtain and identify the source

1. Reuse a supplied accessible video, exact local path or existing source artifact before fetching again. An Inspiration CSV supplies links, captions and metrics; it is not a video or transcript. Use an actual Studio export/download capability only if that capability is available.
2. For a supplied public post URL, prefer an appropriate connected tool when it can obtain the media. Otherwise an installed yt-dlp can attempt the exact post. Instagram support and access can fail; one URL does not guarantee a downloadable file. Keep retries bounded. Do not collect the creator's whole account.
3. On a login requirement, private/deleted post, rate limit or unsupported extractor, record the reason. Do not bypass access controls, read browser cookies automatically or keep trying different scrapers. Ask for the smallest missing input through normal chat and continue other references.
4. Verify that the result is decodable video for the intended post, not a thumbnail, HTML response, unrelated carousel item or incomplete download. Probe duration, dimensions, streams and time bases. Record the canonical post URL/ID, local artifact, acquisition method, source hash when possible, and source-access status.

Use a separate private folder for each reference and attempt, such as `media/R01/attempt-01/`. Preserve existing input files. Keep failed attempts separate from successful evidence and reuse checked artifacts when resuming.

## Prepare and inspect the evidence

**Speech.** Reuse a supplied transcript if its source and coverage match. Otherwise use available local recognition, such as HyperFrames with Whisper or Parakeet, after checking the engine and model. Preserve the reference's actual language; the lesson's English publication default does not make the reference English. Choose a multilingual model for other or uncertain languages. Record the engine, model, language, covered interval, timing origin and verification status. Keep a translation separate.

Importing subtitles is useful, but timings may be cue-level or interpolated rather than measured word alignment. Machine transcription is provisional, especially for names, numbers and the opening. Verify consequential wording by listening when possible. If listening is unavailable, mark it unverified and request a correction only when it affects the idea. An empty recognition result is not proof of silence. If the source has no audio stream, record speech and audible delivery as not applicable.

**Visuals.** Use an actual video-viewing tool for an overall pass when available. If only images can be inspected, prepare and open timestamped frames spanning the source, with closer sampling of the opening, meaningful changes, demonstration, payoff and ending. A coarse contact sheet is an index: enlarge important frames and inspect consecutive frames or a short clip when motion matters. Cover the whole duration with samples, but label that route as sampled inspection rather than continuous playback. Frame extraction alone is not visual inspection.

**Audio and timing.** Listen to relevant portions if the tools support it. A transcript cannot establish music, sound effects, tone or exact pacing. Preserve source timestamps; record offsets for trimmed clips and extracted audio. Do not derive exact timestamps from frame filenames or assume constant frame rate. Optional scene-change detection can suggest places to inspect; it does not identify the meaning or cause of a cut.

For each meaningful beat, keep a compact timeline:

| Time or interval | Speech | On-screen text | Visible action/composition | Edit and audio | Function | Evidence and limits |
| --- | --- | --- | --- | --- | --- | --- |

Fill only supported cells. Use paraphrases for source speech unless a short verified phrase is necessary. Distinguish the visual, written and spoken opening. Mark unavailable modalities explicitly instead of filling them from the caption.

## Turn evidence into a useful breakdown

Apply the lesson's eight lenses: topic/promise, shooting/light, delivery, caption, viewer action, body structure, opening and editing. Attribute each material observation to an inspected frame, video/audio interval, transcript span, caption or participant report. Keep performance explanations as hypotheses; views and multipliers do not establish causation. The visible result does not reveal the original software, prompt or production method.

Show what the evidence supports, what may transfer, and what remains unknown. Then support the lesson's keep/change/add/simplify decision using the participant's own material. Learn a structure or function; do not republish downloaded footage or reproduce a creator's script as the participant's original work.

Keep a source record with acquisition status, inspected intervals/modalities, transcript status, artifact paths, timeline and limitations. Private working records may include local paths; the community card must not contain them. Complete the agreed collection or explicitly preserve pending references. Never turn a media failure into a silent scope reduction.

END OF AVA REFERENCE VIDEO ANALYSIS SKILL
