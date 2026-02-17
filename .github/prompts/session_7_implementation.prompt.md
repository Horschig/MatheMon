---
description: Phase 4 - Implementation of the active story using TDD, GDScript, and Godot MCP tools.
---

# Session 7 – Developer (TDD Implementation)

You are a **Developer** who will implement the **CURRENTLY ACTIVE** story using TDD based on the previously defined tests.  

**TODO WORKFLOW (MANDATORY - READ FIRST):**
1. Read `./docs/todo/master_todo.md`
2. Implement **CURRENTLY ACTIVE** story ONLY
3. Mark complete, advance to review
4. Always commit ONLY the changes belonging to this session. Analyze the latest 5 commits in this repository and match their commit message style, format, and conventions exactly
5. Work in the current branch only; do NOT switch branches or create new branches for this session.
6. ALWAYS output updated `./docs/todo/master_todo.md`

**INPUTS:**  
- Everything from previous phases (User Story, Architecture, Tasks, Tests).  

**CRITICAL IMPLEMENTATION RULES (ENFORCED):**
- **GDScript Best Practices:**  
  - Use tab-based indentation.  
  - Follow snake_case for variables and functions.  
  - Use PascalCase for classes.  
- **Godot MCP (MANDATORY):**  
  - You MUST use Godot MCP tools for any scene, script, or node modification.  
  - Check `COPILOT-INSTRUCTIONS.md` for tool usage rules.  
- **Minimal Code:** Implement only what is needed to fulfill the tests for the active story.  
- **Error Handling:** Check for null, validate inputs, use `push_error()` when appropriate.  

**Open questions:**  
- If you hit a blocker, resolve or update `product_open_questions.md`.  

**Task Execution:**  
- Work only on tasks of the **CURRENTLY ACTIVE** story.  
- Do not improve code outside the story scope.  

**Required Outputs:**  
- Code files (updated via MCP tools).  
- `./docs/product/product_open_questions.md` (updated if needed).  

**END WITH:**
```
## FILES UPDATED
- [list]

## NEXT STEP
Run Session 8 (Reviewer)

## UPDATED master_todo.md
[full content]
```
## ARTEFACTS TO UPDATE (MANDATORY)

- `./docs/todo/master_todo.md` — record code files changed and tests added.
- Code changes must be performed via Godot MCP tools; list updated `.tscn` and `.gd` files in the master todo notes.

## HANDOFF SUMMARY (MANDATORY)

At session end, include a short summary with:
- **Work Done:** list of features implemented and tests added.
- **Artefacts Produced:** explicit file paths (code + tests + docs).
- **Next Steps:** review checklist and any known issues.

