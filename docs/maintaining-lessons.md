# Maintaining AVA lessons

Each lesson should help a participant make a useful decision or finish a concrete piece of work. Keep the learner's route clear as the library grows.

## Find the lesson

Use the [course map](../lessons/README.md). The numbered folders follow the learning sequence. Keep their paths stable after sharing them in the community.

Within a finished lesson, use these names where the material exists:

- `lesson.md` for the main English explanation and exercise.
- `workflow.en.txt` for the complete, self-contained English workflow.
- `start.en.txt` for the single ready-to-copy command containing the direct public workflow URL.
- `troubleshooting.md` for participant help.
- `downloads/` for printable guides and other downloads.
- `examples/` for clearly labeled examples and matching context files.

A lesson may also retain a validated source workflow in another language. Keep unfinished outlines clearly labeled as planned. Add files when their content exists; an empty workflow should not appear to be runnable.

## Write for the participant

Begin with a recognizable situation and explain what the participant will finish with. Use Roman's supplied experience where it helps. Follow the explanation with a concrete example, then give the steps to try it.

Write in connected, conversational paragraphs. Use short sentences for emphasis when useful and lists for choices or instructions. Explain a term when the participant first needs it. Show why a question or step matters to the decision that follows.

Keep the examples specific and the promises tied to the exercise. A chosen goal, usable passport or recorded video is a concrete lesson outcome. Do not invent a participant case, personal result or performance guarantee to make the explanation stronger.

Use the [lesson outline](../templates/lesson-template.md) as a starting point. The exact length and section count can vary with the task.

## Show the time commitment

Place a **Time** block near the result in every lesson. Give a practical total range and a short stage-by-stage breakdown that adds up to it. Name the relevant scope and starting inputs, such as an existing collection of six references.

Separate active work from waiting for data collection, rendering, AI replies or file generation. Mark unmeasured timings as planning estimates; one participant's elapsed chat time is not a typical duration. Explain when existing work saves time, when a larger scope adds time and how to pause and resume. Keep the native Skool lesson and teaching page consistent. Do not reduce the agreed work just to fit the estimate.

## Launch every lesson from its public link

Use one short command with the direct URL of the lesson's complete `workflow.en.txt`. Keep all operational instructions inside that file, including an opening version, complete-read gate and final end marker. A title, search result or truncated response is insufficient. If a tool truncates output, read the remaining content; if the file cannot be accessed, explain the limitation rather than inventing a session.

Participants do not download or attach workflows, clone the repository or copy a second prompt. Keep the exact launch line consistent across `start.en.txt`, README, the teaching page, native Skool copy and illustrations or PDF guides. Existing alternative launch paths should point to the same instructions. Do not give planned lessons a working launch link before their complete workflow exists.

Personal context is separate from public lesson instructions. Reuse confirmed participant context already supplied in the same conversation; in a new chat, ask only for the missing personal input. Do not assume cross-chat memory or search unrelated folders. Private passports, exports and media must never be committed to this repository. Explain any actual collection or source-media inputs when their practical step needs them.

Before publication, verify the public file is readable in full, the marker matches the lesson, launch routes resolve correctly and old mandatory-download instructions are removed from active materials. A retrieval/structure check does not count as a completed participant run.

## Maintain the workflow and outputs

A workflow must carry the full instructions needed to run its lesson. Keep its version explicit. Do not make it depend on private author files, previous chat memory or a tool that the target environment does not provide.

Technical skills may provide installation guidance and command recipes, as in Lesson 4's reference-video analysis. Keep the essential procedure, setup decision, authorization handling and fallback inside the complete workflow. The assistant handles approved installation and file transfer; participants do not need a second launch prompt or a manual skill download. Distinguish installed instructions, executable tools, model files and host visual-inspection capabilities. Verify setup with actual media and known speech. Report what was inspected rather than treating extraction or package installation as a completed analysis.

For an interview, preserve one question at a time, the ability to answer in the participant's own words, progress recovery and review of the final draft. Accept an actual answer before advancing. Generated documents should use the same confirmed information.

When a participant already has context from an earlier lesson, use that supplied context and clarify what has changed. Do not repeat every question or fill missing facts from unrelated chats.

## Check and package the change

Read the revised lesson as a participant: the purpose, starting instructions and finish should be clear. Check relative links from the repository and from any downloadable archive. For changed PDFs, inspect every page and check its text against the source data.

Update `manifest.json` with the SHA-256 hash and byte size of each distributable file. Exclude the manifest itself, `.git/` and ignored local files. Regenerate any archives affected by the edit.

Record the change in [CHANGELOG.md](../CHANGELOG.md). Update the course map when a lesson's status changes and [compatibility notes](compatibility.md) when a live test or supported environment changes. A structural check and a participant test are different kinds of evidence.

For a GitHub update, inspect the current remote state, commit the intended files and verify the resulting paths and content before sharing the final link. Add public workflow URLs to community materials only after those URLs exist.


## Maintain the later-lesson handoffs

Use [lesson-handoffs.md](lesson-handoffs.md) for cumulative identity and readiness rules. Keep all carried task/reference/idea records, and link script revisions, opening variants, reviewed videos, actual publications and dated result snapshots explicitly. A working batch is not a silent deletion of the remaining queue.

New written workflows may be available on GitHub as clearly labeled drafts before their first live participant run. Keep that status distinct from community publication. The author review/Skool preparation package and personal outputs belong outside this repository. Use [pilot-checks-05-09.md](pilot-checks-05-09.md) for meaningful first-run checks; do not relabel document checks or fictional examples as participant completion.
