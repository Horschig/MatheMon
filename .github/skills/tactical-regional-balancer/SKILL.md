---
name: tactical-regional-balancer
description: Workflow for analyzing and adjusting game balance across regional leagues and tactical simulations. Use when interpreting benchmark results or fine-tuning match parameters.
---

# Tactical & Regional Balancer

Mathematical and technical framework for ensuring "BRUTAL" but fair competition.

## Workflow

1. **Run Benchmarks**: Execute tactical simulation suites via GUT CLI.
2. **Analysis**: Parse results (e.g., `test_100_final_v2.txt`) for statistical outliers.
3. **Lookup**: Match observations against [benchmark-patterns.md](references/benchmark-patterns.md).
4. **Tuning**: 
   - Apply small, specific adjustments (2-5%) to Species or Team Resources.
   - Modify simulation logic in `MatchService.gd`.
5. **Validation**: Re-run benchmarks to confirm the delta moved toward target parity.

## Guidelines
- **Embrace Asymmetry**: Species should feel unique, but their "point value" in a match must remain comparable.
- **Data-Driven**: Never adjust stats based on a single match; use 100+ simulation runs.
- **Regression Check**: Ensure fixes for one region don't break the meta in another.

## Artefacts to Update (balancing)

- When adjusting parameters, update the corresponding `.tres` or `src/services/MatchService.gd` and add the change to `./docs/todo/master_todo.md` under the relevant story (e.g., `US-AI-009`).
- Add benchmark runs and results files to `docs/benchmarks/` and reference them in the master todo for traceability.
- Commit test harness updates separately and include a short analysis in the PR description.
