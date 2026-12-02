# DECISIONS

## 2026-11-29 D.5 Journal selection
- Chosen: Frontiers in Plant Science, section Plant Breeding. Weighted score 4.25 (next: Microbiology 3.45; Forests & Global Change 3.25; Big Data 3.25).
- Why: only Q1 Frontiers journal with measured median submission->acceptance <= 50 d (50 d, n=60; Plant Breeding 54 d, n=50), JIF 5.9, and the Plant Breeding section routinely publishes genomic-prediction papers on public data (computational fit).
- Alternatives rejected: Front. AI (Q1, JIF 6.7, but median 81 d), Digital Health (75.5 d), Bioinformatics (71.5 d), Big Data (70 d, borderline, low similarity), Microbiology (58 d, low computational fit), Forests & Global Change (54 d, fit 3). Q2/Q3 journals (Genetics, Neuroscience, Robotics & AI, Computer Science, Oncology, Psychiatry, Neurorobotics, Cardiovascular Medicine, Environmental Science, Ecology & Evolution, Sustainable Food Systems, Molecular Biosciences, Neurology) fail hard filter 1.
- Sibling separation: siblings (f_1..f_3) have not chosen journals yet; same journal would be allowed anyway.

## 2026-11-29 E.2/E.3 Topic selection
- Chosen: C1 — distribution-free prediction intervals and FDR-controlled line selection for genomic prediction under realistic breeding shifts (new families, new years/environments, distant populations), with a relatedness-aware calibration scheme.
- Alternatives: 15 others in literature/candidates.md; C14, C2, C5, C12, C15 failed the kill test (subsumed, incremental, or too close to 2025-2026 work).
- Siblings: none had chosen a topic (STATE/siblings.md); C1 is outside the default ML/medical domains. Recheck before topic-frozen.

## 2026-11-29 Topic C1 withdrawn (sibling overlap)
- Evidence: STATE/siblings.md (recheck 2). Decision rule E.2b.5: higher N changes direction. Journal stays Frontiers in Plant Science (allowed to share a journal).
- Return to E.2 with new candidate list excluding conformal-GP topics and sibling primary datasets.

## 2026-11-29 Topic round 2 -> R1 (R-protein predictor re-evaluation)
- Alternatives: R2 phenomic calibration transfer (failed: only 2 open spectral datasets), R8 gas-exchange PIML (prior art + access risk); 12 others scored lower (literature/candidates.md).
- Journal unchanged (Front. Plant Sci.); likely section Plant Bioinformatics or Plant Pathogen Interactions (to be decided with E.6 reference set).

## 2026-11-30 Post-hoc decomposition of E2 N_dev AUROC (exploratory)
- Observation: P-vs-N_dev AUROC 0.84-0.94 for several models, but restricted to architecture-matched positives every model is <=0.51. Decision: report both; treat the matched analysis as exploratory (added to PREREGISTRATION deviations before any release run).

## 2026-11-30 Title (H.2, provisional)
- Top 5: #1, #6, #11, #21, #23 (manuscript/title_candidates.md). Choice: #1, pending release results.

## 2026-11-30 Title revised (after review batch 1)
- v1 title "Plant resistance-protein predictors recognise receptor architecture, not immune function" overstated (reviewers R00/R01/R03/R04): the "not immune function" claim is undecided, not shown.
- New title: "Resistance-protein predictors flag developmental receptor kinases as plant immune receptors" — states the robust, surprising finding (developmental receptors called R) without the unsupported negative. Running title: "R-protein predictors and receptor architecture".

## 2026-12-02 (session 2) — E3 drop-dominant correction + E5 novelty iteration
- E3 drop-dominant BLAST AUROC: prior sessions reported 0.616 and a cluster-bootstrap CI including 0.5, and framed the homology result as "fragile/undecided". Re-running under amendment A6 (2,000 perms, adaptive fold count fixed in commit 885ec6d) gives drop-dominant 0.776, leave-one-cluster-out jackknife 0.776-0.872, bootstrap 95% CI [0.638, 0.963] (excludes 0.5), p<0.001. Independently reproduced (manual fold-weighted AUROC = 0.776). The 0.616 was a fold-count artifact. Decision: reframe E3 to the corrected, robust result — homology to known immune receptors separates immune from developmental LRR receptors; the learned composition/PLM features do not exceed their nulls, so they add nothing beyond homology; homology does not generalise to distant R genes (external 0%). This is more robust AND addresses R11-1 (FATAL novelty) by providing a robust finding, not a fragile one.
- E5 (amendment A7, novelty E.6.5): causal perturbation attribution of the released PRGminer. Result: the call is a dipeptide-composition readout — invariant to dipeptide-preserving reordering (median ΔP 0; 98.7% within 0.01), unchanged by deleting the NB-ARC domain that defines an NLR (98.5% of NLRs still called R; median 28% of sequence removed), collapses only under 0th-order shuffle (99%->51%). Pre-registered predictions: 0th-order collapse confirmed; strict exact-invariance withdrawn per its own failure criterion (max |ΔP| 0.086 from PRGminer's non-overlapping str.count DPC) and replaced by near-invariance; localized domain-dependence refuted (opposite of prediction — signal is distributed composition). Reported honestly.
