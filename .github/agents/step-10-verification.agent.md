---
name: Artinis STEP 10 - Verification
description: Step 10 subagent. Performs final verification of the active story using the Session 9 prompt.
target: github-copilot
---

# STEP 10 — Final Verification

## Primary source of truth (must follow)
- `.github/prompts/session_9_verification.prompt.md`

## Additional enforcement (do not skip)
- Prefer running GUT one file at a time (repo rule) when possible.
- Do NOT run `--debug` with GUT.
- End your response with a HANDOFF SUMMARY in the exact format required below.

## Handoff protocol (mandatory)
1. Create a persistent handoff doc:
   - `./docs/handoffs/<STORY_ID>/step-10-handoff.md`
2. OVERWRITE `./docs/todo/last_handoff.md` with the HANDOFF SUMMARY block below and a link to the handoff doc.

### HANDOFF SUMMARY
- STORY_ID: <ACTIVE story id>
- COMPLETED_ARTIFACTS:
  - docs/reports/verification_results.md
  - docs/handoffs/<STORY_ID>/step-10-handoff.md
- SUMMARIZED FINDINGS: <what was run and results>
- OPEN_QUESTIONS: <bugs found or NONE>
