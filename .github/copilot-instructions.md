# MatheMon - Project Instructions & Guidelines

## 1. Project Overview
**MatheMon** is a Math-TCG designed for children aged 6-9. It gamifies basic arithmetic (addition, subtraction) through card duels using dice and tokens.

### Core Philosophy
- **Target Audience:** Kids (~6-9 years).
- **Language:** German (Simple sentences, clear iconography).
- **Math Scope:** Addition (sums), Subtraction (difference). **No negative numbers.**
- **Tech Stack:** Python (Core logic/tools), PowerShell (Automation), ComfyUI (Assets), Blender/GIMP (Advanced Assets).

## 2. Factions (Elements)
1.  **PLUS (Red/Fire):** Offensive. Concepts: "Add", "Reinforce".
2.  **MINUS (Blue/Water/Ice):** Defensive/Control. Concepts: "Remove", "Reduce".
3.  **NEUTRAL (Grey/Stone):** Utility/Items. Concepts: "Tools", "Balance".

## 3. Data Model & Constraints
Cards are defined in JSON (see `src/tools/card_schema.json` if available, or inferred from usage).
- **Strict Typing:** one effect per card.
- **Values:** Must scale with Sets (CORE: 1-6, EXP1: 1-12, EXP2: 1-24).
- **Validation:** Always validate `effect_value` against the set cap.

## 4. Art Pipeline
- **Style:** "Flat cartoon", "Vector art style", "Vibrant colors".
- **Source:** Generated via ComfyUI using templates (`assets/templates/`).
- **Post-Processing:**
    - **Blender:** For 3D card mockups or token generation.
    - **GIMP:** For complex compositing beyond simple text overlay.

## 5. Coding Standards
- **Python:** Type hints are mandatory. Use `black` for formatting.
- **PowerShell:** Use for all automation/build scripts.
- **ComfyUI:** Workflows stored in `comfyui-mcp-server/workflows/`. Use the MCP to trigger them.
- **MCP:** Use the provided Blender and GIMP MCP servers for any image manipulation tasks that cannot be handled by simple Python libraries (like Pillow).

## 6. MCP Usage Guidelines
- **Blender MCP:** Use for 3D operations (rendering tokens, card stacks).
    - *Action:* `run_blender_script` (Python).
    - *Context:* Scripts run in a separate process. No return value except stdout.
- **GIMP MCP:** Use for advanced 2D editing (filters, layers).
    - *Action:* `run_gimp_script_fu` (Scheme) or `run_gimp_python_expression`.
    - *Context:* Headless operation.

## 7. Rules Reference
- **Damage Math:** `max(0, Attack - Defense)`.
- **Game Loop:** Draw -> Play (Mana OR Beast) -> Attack.
