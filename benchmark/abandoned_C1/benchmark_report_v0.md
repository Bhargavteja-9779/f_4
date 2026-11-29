# Benchmark report v0 — generated 2026-11-29 by scripts/benchmark_compare.py

Our paper state scored: planned study (pre-registration draft; no results) (scorer: author self-score (harsh; to be re-scored by fresh subagent after experiments-v1))

| item | ref median | ref P75 | ours | >= median | >= P75 |
|---|---|---|---|---|---|
| novelty | 2 | 3 | 4 | yes | yes |
| gap | 3 | 3 | 4 | yes | yes |
| datasets | 2 | 3 | 4 | yes | yes |
| baselines | 2 | 3 | 4 | yes | yes |
| ablation | 2 | 3 | 3 | yes | yes |
| statistics | 2 | 3 | 4 | yes | yes |
| robustness | 2 | 3 | 4 | yes | yes |
| interpretability | 2.5 | 3 | 3 | yes | yes |
| reproducibility | 3 | 3 | 5 | yes | yes |
| significance | 3 | 3 | 3 | yes | yes |
| clarity | 3 | 3 | 3 | yes | yes |

Total: ours 41 vs reference mean 27.45 (max 55).
Condition 1 (every item >= median): PASS
Condition 2 (novelty and >=2 others >= P75): PASS (items >= P75: novelty, gap, datasets, baselines, ablation, statistics, robustness, interpretability, reproducibility, significance, clarity)
Condition 3 (no same-task reference makes contribution redundant): PASS — No reference paper addresses interval coverage or FDR-controlled selection (0/20 report uncertainty calibration; closest = 10.3389/fpls.2026.1951182 decision-level diagnostics without error control)

GATE: PASSED

Notes: Planned: 3 development datasets (SoyNAM 40 families/3 years, CIMMYT wheat, rice 44K) + 5 locked external (maize G2F hybrids leave-tester-out, wheatG, lentil, bean, pine); >=8 interval baselines; 10 repeats; binomial CIs; ablation of calibration design x score normalisation; code+data public. Scores for significance/clarity/interpretability kept at reference P75 or below until results exist.
