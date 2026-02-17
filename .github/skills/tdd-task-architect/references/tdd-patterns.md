# TDD Patterns for GDScript

## Red-Green-Refactor Cycle

1. **RED**: Write a failing test in `tests/unit/` or `tests/integration/`.
   - Run via: `& "D:/Godot/C#/Godot_v4.3-stable_mono_win64.exe" --headless --path . -s addons/gut/gut_cmdln.gd -gtest=res://tests/unit/test_name.gd`
2. **GREEN**: Implement minimal logic.
   - Avoid extra features.
3. **REFACTOR**: Cleanup code.
   - Run all tests again.

## Example Task Sequence
- [ ] TSK-001: Create `tests/unit/test_league_stats.gd` and define `test_points_calculation_from_win`.
- [ ] TSK-002: Implement points logic in `LeagueService.gd`.
- [ ] TSK-003: Add `test_points_calculation_from_draw`.
- [ ] TSK-004: Implement draw logic.
- [ ] TSK-005: Integrate standings refresh in `LeagueMenu.tscn`.
