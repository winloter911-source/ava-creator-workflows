# Compatibility and validation

## Supported route for this release

Use Codex desktop with real question-card and file-creation tools. The workflow names tools conditionally and requires the assistant to respect the capabilities and permissions actually available in the current session.

On 7 December 2026, the Russian 1.2-codex-test workflow completed a second live participant run. The record contains 17 answers through final confirmation, a completed saved state and the four requested deliverables. The participant reported that the run was successful. There were no reports of disappearing cards in that run.

The English 1.0.0 workflow adapts that source and preserves its interview and card-waiting sequence. Its document structure, examples, downloads and file consistency are checked during packaging. A separate full English participant run has not yet been recorded. This is not a claim that every app, account or future client version behaves identically.

## Lesson 2 pilot

On 8 December 2026, one participant completed Lesson 2 workflow `ava.lesson-02.en/0.1.0` in Russian. The conversation includes explicit final confirmation and four generated files. The supplied Lesson 1 goal, ordered priorities, viewer action/readiness and measurement fields were preserved. A card was restored after a reported accidental skip, and ordinary messages were accepted as answers.

The full turn took about 22 minutes, including time awaiting answers and file creation. It showed 11 question cards, including a restored card and a revised confirmation. These describe one run, not a typical duration or a fixed questionnaire length.

The run exposed issues: missing attachments led the facilitator to search for substitute contexts; single-priority questions created unnecessary narrowing; audience context and task-to-content connections remained too broad; a stale evidence note survived in the final context. The participant corrected the overly narrow interpretation before confirming the final passport. Completion of the run does not mean those issues were absent.

The `ava.lesson-02.en/0.2.0` pilot addressed these findings in the workflow and launch messages. It kept the existing question-card block, supported exploring several tasks, added practical audience context and task-to-content mapping, made the reference handoff more concrete and required final consistency checks. It added fields to the cumulative `ava.content-passport/1.1` context while retaining compatibility with older inputs.

On 9 December 2026, a second Russian run completed using 0.2.0 and the explicitly named Lesson 1 TXT file. The final brief includes the audience's practical role and starting stage, five task groups, demonstrations and reference-search directions. The participant confirmed it, all four files were created, and the three-page PDF was reviewed. The source file hash still matches; the goal and priorities are preserved in meaning. The run took about 31 minutes including answer waits and file generation, with 11 question cards. This does not establish a typical completion time.

The participant still had to correct a starter set that appeared narrower than the intended scope. The JSON also serialized goals as strings and renamed some common fields, differing from the published example's structure despite preserving the meaning. Revision `ava.lesson-02.en/0.2.1` makes the full task map precede any starter selection and specifies canonical JSON field shapes. The core question-card block remains unchanged.

Packaging checks cover workflow section structure, preservation of the card block, local links, the example's carried goal and priorities, JSON validity and consistency with its text and PDF. All three example PDF pages are visually inspected. These are document and packaging checks, not execution of the interview by a participant.

The content objective was achieved in the second Russian run; the 0.2.1 refinements have only document and packaging checks so far. Its full-map presentation and JSON output shape still need a focused execution check. The second run used valid explicit paths, so it did not exercise the missing-attachment fallback. A separate full English run and other applications remain unvalidated. The example files demonstrate the 0.2.0 output with canonical field shapes; they are fictional and are not another participant test.

## Other applications

ChatGPT and Claude can use written instructions and participant context, but this release has not been validated end to end in those applications. Their question controls and file tools may differ. Do not assume that a GitHub link adds the same interface to every client.

Keep the confirmed text or JSON passport when moving to another app or a new chat. Provide it explicitly as input rather than relying on automatic transfer of earlier conversations.

## Desktop references

- [Official desktop quickstart](https://learn.chatgpt.com/docs/quickstart)
- [Projects and starting a new chat](https://learn.chatgpt.com/docs/projects)
- [Prompting and dictation](https://learn.chatgpt.com/docs/prompting)

The native question-card waiting behavior is based on the tested session and its available tools, not on a promise that an app defect has been fixed by this repository.
