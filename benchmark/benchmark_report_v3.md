# Benchmark report v3 — generated 2026-12-03 by scripts/benchmark_compare.py

Our paper state scored: session 16 manuscript (retitled; A10/A11 done; code on request) (scorer: fresh subagent (no author notes))

| item | ref median | ref P75 | ours | >= median | >= P75 |
|---|---|---|---|---|---|
| novelty | 3 | 3 | 3 | yes | yes |
| gap | 3 | 3 | 4 | yes | yes |
| datasets | 3 | 3.25 | 4 | yes | yes |
| baselines | 2.5 | 4 | 3 | yes | no |
| ablation | 2 | 4 | 4 | yes | yes |
| statistics | 2 | 2.25 | 4 | yes | yes |
| robustness | 2 | 2.25 | 5 | yes | yes |
| interpretability | 3 | 3 | 4 | yes | yes |
| reproducibility | 2 | 3 | 2 | yes | no |
| significance | 3 | 3 | 3 | yes | yes |
| clarity | 3 | 3 | 3 | yes | yes |

Total: ours 39 vs reference mean 28.25 (max 55).
Condition 1 (every item >= median): PASS
Condition 2 (novelty and >=2 others >= P75): PASS (items >= P75: novelty, gap, datasets, ablation, statistics, robustness, interpretability, significance, clarity)
Condition 3 (no same-task reference makes contribution redundant): PASS — Not redundant: the only same-task reference paper (PRGminer, 10.3389/fpls.2025.1411525) is the object of the audit, and no reference paper tests R-protein predictors against experimentally labelled developmental receptor decoys under identity-clustered splits.

GATE: PASSED

Notes: Reproducibility scores 2 because code, benchmark lists, splits and per-run results are only 'on request' (as with the no-code reference papers), though every source is public and the methods are detailed. Baselines score 3 because PRGminer is the only published tool run as released and the others are re-implementations. Novelty scores 3 because the authors say the protocol is borrowed, H1/H3 are near-tautological and the decisive within-architecture test (85 proteins, 11 clusters, post hoc amendments A7/A8) is a negative result. Clarity scores 3 because the ~9,400-word text carries heavy caveats and internal labels (E3, A7-A11) and still has author/email placeholders.
