# Compatibility and validation

## Supported route for this release

Use Codex desktop with real question-card and file-creation tools. The workflow names tools conditionally and requires the assistant to respect the capabilities and permissions actually available in the current session.

On 7 December 2026, the Russian 1.2-codex-test workflow completed a second live participant run. The record contains 17 answers through final confirmation, a completed saved state and the four requested deliverables. The participant reported that the run was successful. There were no reports of disappearing cards in that run.

The English 1.0.0 workflow adapts that source and preserves its interview and card-waiting sequence. Its document structure, examples, downloads and file consistency are checked during packaging. A separate full English participant run has not yet been recorded. This is not a claim that every app, account or future client version behaves identically.

## Other applications

ChatGPT and Claude can use written instructions and participant context, but this release has not been validated end to end in those applications. Their question controls and file tools may differ. Do not assume that a GitHub link adds the same interface to every client.

Keep the confirmed text or JSON passport when moving to another app or a new chat. Provide it explicitly as input rather than relying on automatic transfer of earlier conversations.

## Desktop references

- [Official desktop quickstart](https://learn.chatgpt.com/docs/quickstart)
- [Projects and starting a new chat](https://learn.chatgpt.com/docs/projects)
- [Prompting and dictation](https://learn.chatgpt.com/docs/prompting)

The native question-card waiting behavior is based on the tested session and its available tools, not on a promise that an app defect has been fixed by this repository.
