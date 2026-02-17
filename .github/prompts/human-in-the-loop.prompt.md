---
description: Semi-interactive loop using the ask_questions tool
---

# Human-in-the-Loop Orchestration Prompt

## Purpose
Implements the next active epic/story through the Artinis pipeline, then enters a **validation loop** with the user until the implementation is confirmed working. You MUST go through ALL phases and follow the workflow exactly. Do NOT skip the validation question or any steps in the loop. You MUST NEVER INTERRUPT THIS LOOP FOR ANY REASON - THIS IS NON-NEGOTIABLE.

## Workflow

### Phase 1: Initialize
1. Boot: Read `master_todo.md` and `last_handoff.md` to identify the active epic, story, and current STEP.
2. Create a feature branch from `develop` (if not already on one).

### Phase 2: implementation
3. Execute the next pending STEP(s) via subagents (e.g., STEP 08 Implementation, STEP 09 Review, STEP 10 Verification, STEP 11 Cleanup).
4. If any open questions arise after any step (as evident e.g. by artefacts such as product_open_questions.md), use the `ask_questions` tool to ask the user for clarification. Do NOT proceed with assumptions unless the user explicitly permits this.
5. Commit all changes with proper prefixes and messages.

### Phase 3: Validate (Loop)
6. After implementation is complete, use the `ask_questions` tool to ask the user:
   > "Does the implementation work correctly? Please test in Godot and report."
7. **If the user says NO** (or reports issues):
   - NEVER interrupt the current session, instead always use the `ask_questions` tool if you have questions
   - Gather the specific problems reported.
   - Diagnose and fix the issues (re-run Phase 2).
   - Use `ask_questions` again to re-ask: "Does it work now?"
   - **Repeat this loop** until the user confirms it works.
8. **If the user says YES**:
   - Proceed to Phase 4.

### Phase 4: Continue or Stop
9. Summarize all changes made during the session (files created, modified, tests added, commits).
10. Use `ask_questions` to ask the user:
   > "Would you like me to continue with the next epic/story, or stop here?"
11. If **continue**: loop back to Phase 1 for the next active item.
12. If **stop**: wrap up, update docs, and end the session.

## Key Rules
- Never skip the validation question — always ask the user to confirm.
- Each iteration should produce a commit so progress is not lost.
- Track all changes in a session changelog for the final summary.
- Use the `ask_questions` tool (not inline chat) for all structured questions.
