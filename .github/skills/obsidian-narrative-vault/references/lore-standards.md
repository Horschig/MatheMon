# Obsidian Lore Standards

## Vault Structure
- `Species/`: Individual files for each species (Orc, Elf, Human, etc.).
- `Regions/`: Lore and environmental descriptions for different leagues.
- `Design/`: High-level design documents and math benchmarks.
- `Buildings/`: Descriptions and gameplay roles for city buildings.

## Search Protocol
| Focus Area | Search Query Pattern |
| :--- | :--- |
| Species Stats | `path:Species/[name]` |
| Regional Aesthetic | `path:Regions/[region_name]` |
| Game Mechanics | `path:Design/Mechanics` |

## Mapping Lore to Code
| Narrative Description | Code Implementation |
| :--- | :--- |
| "Relentless strength" | High `base_strength` and `stunning_blow` ability. |
| "Fragile but swift" | High `speed` but low `toughness`. |
| "Economical center" | Bank menu logic and wealth-based multipliers. |

## Syncing Rules
- **Do NOT** modify vault notes directly without explicit user instruction.
- **ALWAYS** quote source notes when suggesting lore-based balancing changes.
