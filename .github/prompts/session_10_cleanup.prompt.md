---
description: Phase 7 - Final cleanup, documentation updates, and closure of the implementation loop.
---

# Session 10 – DevOps / Cleanup (Closing the Loop)

You are in charge of **Cleanup and Final Handover**.  
This session closes the loop for the **CURRENTLY ACTIVE** story.  

**TODO WORKFLOW (MANDATORY - READ FIRST):**
1. Read `./docs/todo/master_todo.md`
2. Perform cleanup for **CURRENTLY ACTIVE** story ONLY
3. Mark story as fully completed in todo list: change `[ ]` to `[x]` for the story
4. **CRITICAL COMPLETION CHECK:**
   - Read the CURRENTLY ACTIVE epic from master_todo.md
   - Check if **ALL** user stories under that epic are marked `[x]`
   - If ANY story is still `[ ]` (incomplete): **STOP HERE** and report incomplete stories; do NOT proceed to step 5
   - If ALL stories are `[x]`: Mark epic as `[x] COMPLETE` and proceed to step 5
5. **AUTO-ACTIVATE NEXT EPIC (only if current epic is 100% complete):**
   - Find the first epic with `[ ]` (incomplete) status in the EPICS list
   - If found: mark it as `[ACTIVE]`, update STATUS line to show new active epic
   - If no incomplete epics remain: mark loop as `[COMPLETE]`
6. Always commit ONLY the changes belonging to this session. Analyze the latest 5 commits in this repository and match their commit message style, format, and conventions exactly
7. Work in the current branch only; do NOT switch branches or create new branches for this session.
8. ALWAYS output updated `./docs/todo/master_todo.md`

**Actions:**  
- Archive temporary notes or logs if they exist.  
- Final check of the directory structure.  
- **MARK STORY COMPLETED** in `./docs/todo/master_todo.md`.  
- **MARK TODO COMPLETED** if all its stories are done.  

**Outcome:**  
- One loop is finished.  
- If more stories/todos remain: The **Story Loop Orchestrator** will trigger a new session start.  

**END WITH:**
```
## SESSION 10 LOG
- Story [Name] completed.
- Epic completion status: [INCOMPLETE / COMPLETE]
- Stories remaining in active epic: [number]
- Next epic activated: [Epic name or NONE]

## FINAL STATUS
[RESUME CURRENT EPIC / ACTIVATE NEXT EPIC / ALL EPICS COMPLETE]

## UPDATED master_todo.md
[full content]
```

**VALIDATION RULES (ENFORCE THESE):**
- ❌ NEVER advance to next epic if current epic has incomplete stories
- ❌ NEVER auto-activate next epic without explicit verification ALL current stories are `[x]`
- ✅ ALWAYS report which stories remain incomplete if loop must pause
- ✅ ALWAYS update STATUS line atomically with epic activation
## ARTEFACTS TO UPDATE (MANDATORY)

- `./docs/todo/master_todo.md` — mark story and todo item completed and list archived notes.
- `./docs/reports/` — add any final logs or cleanup reports.

## HANDOFF SUMMARY (MANDATORY)

At session end, include a short summary with:
- **Work Done:** cleanup actions performed.
- **Artefacts Produced/Archived:** file paths and locations.
- **Next Steps:** indicate the next active Epic or if the loop is complete.

