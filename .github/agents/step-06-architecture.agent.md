---
name: Artinis STEP 06 - Architecture
description: Step 06 subagent. Produces architecture and implementation plan for the active story using the Session 5 prompt.
target: github-copilot
---

# STEP 06 — Architecture

## Primary source of truth (must follow)
- `.github/prompts/session_5_architecture.prompt.md`

## Additional enforcement (do not skip)
- End your response with a HANDOFF SUMMARY in the exact format required below.
- Write the handoff doc(s) and overwrite `docs/todo/last_handoff.md` as described.

## Handoff protocol (mandatory)
1. Create a persistent handoff doc:
   - `./docs/handoffs/<STORY_ID>/step-06-handoff.md`
2. OVERWRITE `./docs/todo/last_handoff.md` with the HANDOFF SUMMARY block below and a link to the handoff doc.

### HANDOFF SUMMARY
- STORY_ID: <ACTIVE story id>
- COMPLETED_ARTIFACTS:
  - docs/architecture/architecture_overview.md
  - docs/architecture/story_implementation_plan.md
  - docs/architecture/design_decisions.md
  - docs/architecture/architecture_risks_and_questions.md
  - docs/handoffs/<STORY_ID>/step-06-handoff.md
- SUMMARIZED FINDINGS: <key decisions>
- OPEN_QUESTIONS: <remaining questions>
