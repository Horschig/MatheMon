# ComfyUI Variant Configuration

## Denoising Strength Guidelines

- **0.25 - 0.40**: Micro-adjustments (adding scratches, blood, or atmospheric dust).
- **0.45 - 0.60**: Structural additions (changing armor patterns, adding symbols).
- **0.65 - 0.80**: Heavy modification (changing a torso piece, altering a basic stance).

## ControlNet Requirements
Always use ControlNet for variants to preserve character silhouette and perspective.

- **Canny/Lineart**: Essential for armor/weapon derivatives.
- **Depth**: Recommended for lighting changes and 3D volume consistency.
- **Inpaint**: Use when only a specific region (e.g., character's arm) needs modification.
