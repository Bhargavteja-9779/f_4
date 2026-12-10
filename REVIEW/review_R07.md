# Review R07 — Competitor / plant-immunity domain expert (inline, cycle 2)

Note on provenance: the independent R07 subagent terminated on a 5-hour usage limit before writing its review. This pass was conducted by the main session against the revised manuscript and the benchmark files; it is not fully independent and is recorded as such.

Scope: biological correctness of labels, fairness of the PRGminer run and the baselines, and whether the central claim is a strawman.

## Verified sound / fair
- Labels: immune positives are experimentally validated NLRs (RefPlantNLR) plus receptors with experimental GO:0006952 defence evidence; developmental negatives have experimental GO:0032502 evidence and no qualifying defence evidence; NOT-qualified and IEP (expression-only) annotations are excluded (A1); receptors with both kinds of evidence are a separate dual-function class. Spot items handled correctly: BRI1/CLAVATA1 developmental, XA21 recovered as immune, a zygotic-arrest kinase and a stomatal-development receptor (TMM) no longer mislabelled immune (fixed in cycle 1). BAK1 sits among immune positives for want of a qualifying developmental annotation — disclosed (limitation 8) and conservative against the negative result.
- PRGminer is run as distributed (v0.2.0 Phase I, commit 15322bf, its own encoding and 0.5 threshold, no retraining); the 98.6% developmental-R-call rate is not an artefact of re-thresholding. The claim is not a strawman: the paper's point is precisely that the tool cannot distinguish immune from developmental receptor architecture, which is what discovery users need.
- Baselines are not weakened: a tuned RBF-SVM on CKSAAP (prPred-style), AAC+DPC random forest, ESM2 embeddings, BLAST nearest-neighbour, the Pfam architecture rule and length, all on the same cluster-disjoint splits with nested tuning; strong simple and homology baselines are run rather than strawmen.

## Issues
### MODERATE
- **R07-1 (FIXED this cycle). Only the two smallest ESM2 models were tested.** Testing 8M/35M ESM2 for CPU feasibility means the within-architecture non-result bounds small-embedding capacity, not that of a 650M-parameter model or ESM-C; a larger PLM could in principle separate immune from developmental receptors. Added as limitation 9 and tied to the honest "undecided, not closed" framing. needs_experiment: y (larger-PLM rerun on the same benchmark is the stated follow-up).

### MINOR
- **R07-2. External set is NLR-enriched.** The PRGdb 5.0 reference additions are predominantly NLRs, so the ESM2 96% vs BLAST 0% contrast partly re-expresses the architecture-detection story on new sequences; the manuscript already frames it exactly this way ("mirror image"), so this is interpretation-consistent rather than a flaw. needs_experiment: n.
- **R07-3. "Receptor inventories" wording.** The recommendation to treat predicted R genes as receptor inventories is well supported for LRR/NLR architectures but the benchmark's architecture coverage is Pfam-rule-based; fine as written given limitation 5. needs_experiment: n.

## Scores (1–10)
Novelty 6; Rigour 7; Statistics 7; Reproducibility 7; Clarity 7; Journal fit 6.

## Recommendation: MINOR REVISION
The biology and the comparisons are fair; the one substantive gap (model-size scope) is now disclosed. Issue count: FATAL 0, MAJOR 0, MODERATE 1 (fixed), MINOR 2.
