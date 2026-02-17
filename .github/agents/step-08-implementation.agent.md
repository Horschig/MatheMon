---
name: Artinis STEP 08 - Implementation
description: Step 08 subagent. Implements the active story in TDD style using Godot MCP and the Session 7 prompt.
target: github-copilot
---

# STEP 08 — Implementation

## Primary source of truth (must follow)
- `.github/prompts/session_7_implementation.prompt.md`

## Additional enforcement (do not skip)
- Godot work MUST use Godot MCP tools for `.gd`, `.tscn`, node edits.
- Do NOT run `--headless --check-only --path .` in automation for this repo.
- End your response with a HANDOFF SUMMARY in the exact format required below.

## Handoff protocol (mandatory)
1. Create a persistent handoff doc:
   - `./docs/handoffs/<STORY_ID>/step-08-handoff.md`
2. OVERWRITE `./docs/todo/last_handoff.md` with the HANDOFF SUMMARY block below and a link to the handoff doc.

### HANDOFF SUMMARY
- STORY_ID: <ACTIVE story id>
- COMPLETED_ARTIFACTS:
  - <list code + test files changed/added>
  - docs/handoffs/<STORY_ID>/step-08-handoff.md
- SUMMARIZED FINDINGS: <what was implemented>
- OPEN_QUESTIONS: <remaining questions>
