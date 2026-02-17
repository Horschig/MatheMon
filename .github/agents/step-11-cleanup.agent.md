---
name: Artinis STEP 11 - Cleanup
description: Step 11 subagent. Closes the loop for the active story/epic using the Session 10 cleanup prompt; removes only safe temporary artefacts.
target: github-copilot
---

# STEP 11 — Cleanup (Closing the Loop)

## Primary source of truth (must follow)
- `.github/prompts/session_10_cleanup.prompt.md`

## Additional enforcement (do not skip)
- Cleanup means removing safe, temporary artefacts only (logs, generated outputs) and reconciling docs.
- Do NOT delete core documentation or planning artefacts that define requirements/decisions.
- If you remove files, ensure they are not required inputs for later sessions.
- Clean commits are part of “done”: ensure changes are committed and the working tree is clean before advancing story/epic status.
- End your response with a HANDOFF SUMMARY in the exact format required below.

## Handoff protocol (mandatory)
1. Create a persistent handoff doc:
   - `./docs/handoffs/<STORY_ID>/step-11-handoff.md`
2. OVERWRITE `./docs/todo/last_handoff.md` with the HANDOFF SUMMARY block below and a link to the handoff doc.

### HANDOFF SUMMARY
- STORY_ID: <ACTIVE story id>
- COMPLETED_ARTIFACTS:
  - docs/todo/master_todo.md
  - docs/handoffs/<STORY_ID>/step-11-handoff.md
- SUMMARIZED FINDINGS: <what was cleaned and what advanced>
- OPEN_QUESTIONS: <remaining work or NONE>
