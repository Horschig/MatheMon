# Tactical Benchmark Patterns

## Regional Parity Targets
| Region | Focus | Target Win Rate (vs Average) |
| :--- | :--- | :--- |
| Orc Wastes | Physicality / Stuns | 48-52% |
| Elven Woods | Speed / Passing | 48-52% |
| Human Central | Balanced | 50% |

## Simulation Parameters
- **Sample Size**: 100 matches minimum for statistical significance.
- **Outlier Threshold**: > 65% win rate or < 35% win rate for any specific archetype.
- **Injury Cap**: Max 15% severe injury rate per match for high-aggression balance.

## Adjustments Matrix
| Observation | Likely Root Cause | Suggested Pivot |
| :--- | :--- | :--- |
| High-Speed dominance | Stamina decay too low | Increase `stamina_drain_multiplier` by 0.1 |
| Physical teams losing | Stun duration too short | Increase `base_stun_time` in `MatchService` |
| Low scoring games | Tackle success too high | Decrease `defender_tackle_bonus` by 5% |

## Logging References
- `benchmark_cross_region_results.txt`: Overall parity check.
- `tactical_results.txt`: Formation and strategy performance.
- `test_100_final_v2.txt`: Species-specific win/loss data.
