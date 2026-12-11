# AVA Creator Workflows

Practical lessons for turning content ideas into a repeatable process. Start by deciding what your content should achieve.

The [course map](lessons/README.md) shows the full sequence. Lessons 1–3 include written lessons and downloadable workflows. Lesson 4 is ready for its first participant test. Lessons 5–9 describe the planned steps.

## Start with Lesson 1

**Define Your Content Goal** helps you choose a main goal, supporting priorities and a useful next action for your viewer. You finish with a Content Passport that you can reuse in later lessons.

- [Read the lesson](lessons/01-content-goal/lesson.md)
- [Download the English workflow](lessons/01-content-goal/workflow.en.txt)
- [Open the printable lesson guide](lessons/01-content-goal/downloads/lesson-guide.pdf)
- [See a fictional completed passport](lessons/01-content-goal/examples/content-passport.pdf)
- [Get help](lessons/01-content-goal/troubleshooting.md)

Allow roughly 10-15 minutes for the conversation, plus time for file generation. The number of questions depends on your answers.

## Run the lesson

1. Download `workflow.en.txt`. On its GitHub file page, use **Download raw file**. You do not need to clone the repository or run commands.
2. Open a new chat in **Codex desktop** and attach that file. Use a new chat so this run starts with your own fresh answers.
3. Paste the following message:

```text
Read the entire attached workflow.en.txt and run AVA Lesson 1 with me as a new participant.

Use only my answers from this run. Ask one question at a time using real Codex question cards. After sending an asynchronous card, keep the turn open and wait for my actual answer; do not immediately send a final response. Accept both card selections and ordinary chat messages, including dictated text.

After I confirm my passport, create all four deliverables described in the workflow. Start the lesson now.
```

Choose an option or reply in your own words. You can dictate a normal chat message if dictation is available in your app. You do not need to move your answers into another form.

You need access to Codex desktop with question-card and file-creation tools. AVA Studio, ElevenLabs and social account connections are not needed for this lesson. For current installation and account access, use the [official desktop setup guide](https://learn.chatgpt.com/docs/quickstart).

## Start from a link

If your Codex chat can read web links, you can start with this message instead of attaching the file:

```text
Read the entire AVA Lesson 1 workflow at:
https://raw.githubusercontent.com/winloter911-source/ava-creator-workflows/main/lessons/01-content-goal/workflow.en.txt

Run the lesson with me as a new participant. Use only my answers from this run. Ask one question at a time using real Codex question cards. After sending an asynchronous card, keep the turn open and wait for my actual answer. Accept card selections and ordinary messages, including dictated text.

After I confirm my passport, create all four deliverables described in the workflow. If you cannot read the complete file, ask me to download and attach workflow.en.txt before starting. Start the lesson now.
```

The same message is available in [start-from-link.en.txt](lessons/01-content-goal/start-from-link.en.txt). If link access is unavailable, use the attachment steps above. For the tested Russian source, use the [Russian launch message](lessons/01-content-goal/start-from-link.ru.txt).

## What you keep

| File | Use it for |
| --- | --- |
| `content-passport.pdf` | Review your direction and next steps |
| `content-context.txt` | Give the next lesson your confirmed context |
| `content-context.json` | Keep a structured copy of the same decisions |
| `community-card.txt` | Review and share a short result in the community |

Keep your personal files on your computer or in your own chats. Share the short community card when you want feedback; the workflow never posts it for you.

## Helpful commands

- **Back** or **Change my answer** revisits a decision.
- **Pause** saves where you stopped.
- **Continue the lesson** resumes the current question.
- **The card disappeared** asks for the current unanswered card again.

## Languages and compatibility

The main materials are in English. You can ask the facilitator to use another language. The [Russian workflow](lessons/01-content-goal/workflow.ru.txt) is the tested source version.

This release targets Codex desktop. See [compatibility and validation](docs/compatibility.md) before using another app. A link to a workflow does not install native question cards in an app that lacks them.

Release 1.2.1. [Change history](CHANGELOG.md).

## Continue with Lesson 2

**[Understand Your Audience](lessons/02-audience/lesson.md)** uses your own Lesson 1 passport to choose one priority audience, explore what matters to them and define criteria for useful references. You keep an Audience Passport and updated context for Lesson 3.

Attach the [Lesson 2 workflow](lessons/02-audience/workflow.en.txt) and your own `content-context.txt` or `content-context.json`, then use its [launch message](lessons/02-audience/start.en.txt). Two Russian runs are complete; the current workflow adds small refinements from the second review. See [validation notes](docs/compatibility.md) for what was tested and what remains.

## Continue with Lesson 3

**[Find References in Inspiration](lessons/03-inspiration/lesson.md)** connects your audience passport to a real saved collection. Learn what to look for, save useful videos with the heart and return the actual Saved references CSV. All selected references continue into Lesson 4 unless you choose otherwise.

Attach the [workflow](lessons/03-inspiration/workflow.en.txt) and your own Lesson 2 context in a new chat, then use the [launch message](lessons/03-inspiration/start.en.txt). Version 0.2.0 incorporates a completed Russian run's feedback. Its refinements have document checks; see [validation notes](docs/compatibility.md).

## Test Lesson 4

**[Analyze and Adapt Ideas](lessons/04-reference-analysis/lesson.md)** uses your Lesson 3 collection to develop ideas from your own examples. It separates source observations from hypotheses and produces an Idea Blueprint for scriptwriting.

Attach the [pilot workflow](lessons/04-reference-analysis/workflow.en.txt) and your own Lesson 3 context, then use its [launch message](lessons/04-reference-analysis/start.en.txt). This is the first participant pilot, version 0.1.0; no completed live run is claimed.

## Maintaining the materials

Use the [lesson maintenance guide](docs/maintaining-lessons.md) when adding or updating a lesson. Each lesson has its own numbered folder, with the instructions, workflow and examples kept together.
