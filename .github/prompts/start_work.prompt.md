---
description: Starts execution of the workflow using the Artinis Work Orchestrator agent.
---

# Start Work

Use this prompt to begin the workflow loop.

## What to do (mandatory)
- Invoke `runSubagent` with:
  - `agentName`: `artinis-work-orchestrator`
  - `description`: `Start orchestrator loop`
  - `prompt`: Tell it to run its Boot Sequence, then execute the currently ACTIVE step/story from `docs/todo/master_todo.md`.

## Expected result
- The orchestrator reads `docs/todo/master_todo.md` and `docs/todo/last_handoff.md`, then delegates the next STEP to the matching STEP agent.
