---
name: Artinis STEP 09 - Code Review
description: Step 09 subagent. Reviews the active story implementation (no code changes) using the Session 8 prompt.
target: github-copilot
---

# STEP 09 — Code Review (No implementation)

## Primary source of truth (must follow)
- `.github/prompts/session_8_review.prompt.md`

## Additional enforcement (do not skip)
- Do NOT implement fixes in this step.
- End your response with a HANDOFF SUMMARY in the exact format required below.

## Handoff protocol (mandatory)
1. Create a persistent handoff doc:
   - `./docs/handoffs/<STORY_ID>/step-09-handoff.md`
2. OVERWRITE `./docs/todo/last_handoff.md` with the HANDOFF SUMMARY block below and a link to the handoff doc.

### HANDOFF SUMMARY
- STORY_ID: <ACTIVE story id>
- COMPLETED_ARTIFACTS:
  - docs/reports/review_report.md
  - docs/handoffs/<STORY_ID>/step-09-handoff.md
- SUMMARIZED FINDINGS: <pass/fail + required fixes>
- OPEN_QUESTIONS: <remaining questions>
