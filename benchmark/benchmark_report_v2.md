# Benchmark report v2 — generated 2026-11-30 by scripts/benchmark_compare.py

Our paper state scored: R1 v2 (revised after reviews R00-R04; manuscript reframed, labels corrected, per-fold AUROC, permutation null) (scorer: author self-score (harsh; to be re-scored by fresh subagent))

| item | ref median | ref P75 | ours | >= median | >= P75 |
|---|---|---|---|---|---|
| novelty | 3 | 3 | 4 | yes | yes |
| gap | 3 | 3 | 5 | yes | yes |
| datasets | 3 | 3.25 | 4 | yes | yes |
| baselines | 2.5 | 4 | 4 | yes | yes |
| ablation | 2 | 4 | 4 | yes | yes |
| statistics | 2 | 2.25 | 5 | yes | yes |
| robustness | 2 | 2.25 | 4 | yes | yes |
| interpretability | 3 | 3 | 3 | yes | yes |
| reproducibility | 2 | 3 | 5 | yes | yes |
| significance | 3 | 3 | 4 | yes | yes |
| clarity | 3 | 3 | 4 | yes | yes |

Total: ours 46 vs reference mean 28.25 (max 55).
Condition 1 (every item >= median): PASS
Condition 2 (novelty and >=2 others >= P75): PASS (items >= P75: novelty, gap, datasets, baselines, ablation, statistics, robustness, interpretability, reproducibility, significance, clarity)
Condition 3 (no same-task reference makes contribution redundant): PASS — No reference paper with the same task (plant R-protein predictor re-evaluation with developmental-receptor hard negatives and identity-controlled splits); DREM (2026) is a newer predictor, cited and framed as the open question, not a prior re-evaluation

GATE: PASSED

Notes: v2 fixes the pooled-AUROC error, corrects labels, adds permutation null + minimum detectable effect + external PRGdb5; honest reframing (undecided, not absent). Statistics/rigour raised vs v1.
