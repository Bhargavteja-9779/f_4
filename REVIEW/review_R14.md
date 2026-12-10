# Review R14 — Statistician (inline, cycle 2)

Note on provenance: the independent R14 subagent terminated on a 5-hour usage limit before writing its review. This pass was conducted by the main session against the revised manuscript and verified against results/statistics_v2.json; it is therefore not fully independent and is recorded as such.

Scope: inference validity of E1–E4, the E3 permutation test and jackknife, multiple-comparison handling, CIs, power.

## Verified sound
- Fold-weighted AUROC is computed WITHIN folds, not pooled across fold-models (src/rprot/e2v2.py tier_metrics; e3v2.fold_auc), correcting the cycle-1 pooled-AUROC error.
- The E3 permutation null permutes labels within subclass and refits the model each time; the compared statistic is the pre-registered seed-0 fold-weighted AUROC (A6), reported with the 10-seed mean as a stability check.
- The leave-one-cluster-out jackknife RETRAINS with the cluster removed from both training and evaluation (scripts/e3_jackknife_retrain.py; tune=False, fold count fixed at 5 and 10 clusters remain after any single drop). The score-level bootstrap that kept the dropped cluster in training was removed (A7b).
- Holm correction is applied across the six methods using each method's own permutation count; p_perm floors (1/(1+n_perm)) are 1/2001 and 1/201 and do not affect any reported conclusion.
- External sensitivities carry Wilson 95% CIs (Table 5); proportions elsewhere use Wilson intervals; E1 uses a Wilson CI.
- Minimum detectable effect is reported as the null 95th percentile; the n=11-cluster power limitation is stated (limitation 2).

## Issues
### MODERATE
- **R14-1 (now fixed under R10-1).** The prose previously asserted the learned methods stayed inside their nulls while ESM2-35M's seed-0 AUROC (0.794) exceeds its null 95th percentile (0.790, p 0.042). Corrected in abstract/Results/Discussion to report the nominal exceedance that does not survive Holm correction (0.21) or the 10-seed mean. Verified consistent after revision.

### MINOR
- **R14-2. Single-seed permutation p.** The permutation p-value is computed on the seed-0 fold split only (2,000/200 permutations); the 10-seed mean is reported alongside as stability but is not itself given a permutation p. This is disclosed (Methods, A6) and does not change the conclusion; a per-seed null averaged over seeds would be the fuller construction. needs_experiment: n.
- **R14-3. drop_dominant estimates are themselves small-sample.** Removing the 48/85 dominant cluster leaves 37 proteins in 10 clusters, so drop_dominant (BLAST 0.609) and the jackknife range (0.61–0.89) are noisy; the manuscript uses them only to show instability, which they support, but the width should not be over-read. Already conveyed by "not stable" / "carried by that single cluster." needs_experiment: n.

## Scores (1–10)
Novelty 6; Rigour 8; Statistics 8 (after R10-1 fix); Reproducibility 7; Clarity 7; Journal fit 6.

## Recommendation: MINOR REVISION
After the R10-1 correction the statistical claims match the numbers. Remaining items are disclosure-level MINOR. Issue count: FATAL 0, MAJOR 0, MODERATE 1 (fixed), MINOR 2.
