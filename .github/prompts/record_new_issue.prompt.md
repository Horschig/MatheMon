---
description: Records a newly reported issue/bug/feature request using the Product Manager subagent and makes it ACTIVE.
---

# Record New Issue

Use this prompt when you want to record a newly reported issue/bug/feature request and prioritize it immediately.

## What to do (mandatory)
1. Invoke a subagent via `runSubagent`:
   - `agentName`: `Artinis STEP 02 - Product Intake` (preferred)
   - fallback `agentName`: `Product Manager`
2. In the `runSubagent.prompt`, include:
   - The user’s issue/feature text verbatim.
   - An explicit instruction to follow `.github/prompts/product_manager.prompt.md`.
   - An explicit instruction to update `docs/todo/master_todo.md` so that:
     - the newly recorded item becomes the ACTIVE item
     - the formerly ACTIVE item is moved to be next-in-line (immediately after the new ACTIVE item)
3. Do not proceed to implementation. Stop after the Product Intake handoff is written.

## Expected result
- `docs/todo/master_todo.md` contains the new issue/feature, prioritized as ACTIVE.
- `docs/todo/last_handoff.md` is overwritten with the Product Intake HANDOFF SUMMARY.
