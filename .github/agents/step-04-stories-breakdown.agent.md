---
name: Artinis STEP 04 - Stories Breakdown
description: Step 04 subagent. Breaks an epic into user stories (docs-only) and updates backlog/todo to make the first story ACTIVE.
target: github-copilot
---

# STEP 04 — Stories Breakdown (Docs-only)

You translate the ACTIVE epic into a small set of implementation-ready user stories.

## Mandatory reads
- `./docs/todo/master_todo.md`
- `./docs/todo/last_handoff.md` (if present)
- `./docs/backlog/epics.md` (if present)
- `./docs/backlog/user_stories.md` (if present)
- `./docs/backlog/story_map.md` (if present)

## What to do
- Create 1–N user stories for the active epic.
- Each story must include:
  - Story ID (US-### or repo’s existing convention)
  - Short description
  - Acceptance criteria (Given/When/Then)
  - Out-of-scope notes
- Update `master_todo.md` to:
  - list the stories under the epic
  - mark exactly ONE story as CURRENTLY ACTIVE (unless project already uses a different convention)
  - set ACTIVE STEP to STEP 05 next

## Outputs (required)
- Update or create: `./docs/backlog/user_stories.md`
- Update or create: `./docs/backlog/story_map.md`
- Update: `./docs/todo/master_todo.md`

## Handoff protocol (mandatory)
1. Create a persistent handoff doc:
   - `./docs/handoffs/<STORY_ID>/step-04-handoff.md`
2. OVERWRITE `./docs/todo/last_handoff.md` with the HANDOFF SUMMARY block below and a link to the handoff doc.

### HANDOFF SUMMARY
- STORY_ID: <ACTIVE story id>
- COMPLETED_ARTIFACTS:
  - docs/backlog/user_stories.md
  - docs/backlog/story_map.md
  - docs/todo/master_todo.md
  - docs/handoffs/<STORY_ID>/step-04-handoff.md
- SUMMARIZED FINDINGS: <stories created + which is active>
- OPEN_QUESTIONS: <remaining questions>
