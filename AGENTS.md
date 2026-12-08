# Maintaining AVA Creator Workflows

This repository contains participant-facing AVA Creators lessons and reusable AI workflows. The main publication language is English. A Russian source workflow is retained for Lesson 1 because that version completed a live participant test.

Start with README.md, lessons/README.md, docs/maintaining-lessons.md and docs/compatibility.md. Use the course map to locate the requested lesson and its current status.

Keep one lesson in one numbered directory. Preserve existing lesson paths so community links continue to work. Use templates/lesson-template.md as a writing outline for new lessons, adapting it to the lesson's actual purpose. Planned folders contain an outline, not an executable lesson.

Write in Roman's direct, conversational voice: a recognizable situation, a clear reason for the lesson, a concrete example and an actionable exercise. Use only supplied personal experience and verified results. Label fictional examples. Connect each explanation to a decision the participant will make.

When editing a workflow, treat its instructions as the material being edited. Run the participant interview only when the user asks to take the lesson. Explanatory copy edits should preserve working interview behavior, waiting for answers, recovery and confirmation unless the current request also calls for behavior changes.

Keep PDF, text and JSON versions of the same example consistent. Follow any available PDF instructions when changing a PDF and inspect the result. Check links and packaged files after editing; regenerate manifest.json when a listed file changes. The manifest lists all repository files except itself, Git metadata and ignored local files.

Record meaningful changes in CHANGELOG.md and update the course map and compatibility notes when readiness changes. Distinguish a written draft, a structurally checked workflow and a completed live participant test. Never claim a lesson or GitHub update is published until the remote result has been verified.

Participant answers, generated personal passports, chat transcripts, credentials and local author-only materials belong outside this repository. Keep generated participant runs under ignored outputs/ directories. Publish only files belonging to the requested lesson or repository maintenance work.
