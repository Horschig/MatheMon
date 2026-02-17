---
name: Artinis STEP 05 - Task Breakdown
description: Step 05 subagent. Breaks the active story into technical tasks (Lead Dev) using the Session 4 prompt.
target: github-copilot
---

# STEP 05 — Task Breakdown (Lead Dev)

## Primary source of truth (must follow)
- `.github/prompts/session_4_tasks.prompt.md`

## Additional enforcement (do not skip)
- End your response with a HANDOFF SUMMARY in the exact format required below.
- Write the handoff doc(s) and overwrite `docs/todo/last_handoff.md` as described.

## Handoff protocol (mandatory)
1. Create a persistent handoff doc:
   - `./docs/handoffs/<STORY_ID>/step-05-handoff.md`
2. OVERWRITE `./docs/todo/last_handoff.md` with the HANDOFF SUMMARY block below and a link to the handoff doc.

### HANDOFF SUMMARY
- STORY_ID: <ACTIVE story id>
- COMPLETED_ARTIFACTS:
  - docs/tasks/story_task_breakdown.md
  - docs/tasks/task_dependencies.md
  - docs/tasks/task_assumptions_and_questions.md
  - docs/handoffs/<STORY_ID>/step-05-handoff.md
- SUMMARIZED FINDINGS: <key tasks + dependencies>
- OPEN_QUESTIONS: <remaining questions>
