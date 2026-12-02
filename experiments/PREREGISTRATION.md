# Pre-registration — R-protein predictor re-evaluation (project f_4)
Registered: 2026-11-29 (git commit timestamp is the proof). No model has been run on any evaluation set at registration time. Only dataset construction and descriptive counts (data/processed/rprot_summary.json) had been computed.

## Hypothesis (one)
Sequence-based plant disease-resistance (R) protein predictors that report near-perfect accuracy learn receptor domain architecture, protein length/composition and close homology rather than immune function; their performance therefore collapses when (a) negatives share the receptor architecture of positives (developmental receptors), (b) negatives are length-matched, and (c) test proteins share <30% identity with training proteins.

## Research questions -> experiments
- RQ1 (published tool): Does the released PRGminer Phase I model (v0.2.0 TFLite, GPL-3, git commit recorded in results) call developmental receptor proteins "R genes"? -> E1: PRGminer on P (RefPlantNLR + P_imm_exp), N_dev, N_gen, N_gen_len (length-matched), and PRGdb reference R genes.
- RQ2 (evaluation protocol): How much do performance estimates of retrained predictors change from random CV to cluster-disjoint CV at 30% identity, and from generic to domain-matched/length-matched negatives? -> E2.
- RQ3 (simple baselines): Do BLAST nearest-neighbour and a Pfam-architecture rule match learned predictors under each protocol? -> E2 baseline rows.
- RQ4 (immune vs developmental receptors): Among receptor-architecture proteins, can any method discriminate experimentally immune from experimentally developmental receptors under 30%-identity cluster-disjoint CV? -> E3 (secondary; small n, reported with CIs regardless of outcome).
- RQ5 (proteome scale): What fraction of Arabidopsis thaliana reference-proteome (UP000006548, one longest isoform per gene) proteins does PRGminer call R, versus counts of NLR- and receptor-architecture proteins, and what is the implied precision under plausible prevalence? -> E4.

## Datasets (frozen definitions; scripts: src/rprot/build_sets.py)
- UniProtKB/Swiss-Prot Viridiplantae, release 2026_04 (42,110 entries); Pfam 39.0 (23 receptor-relevant HMMs, hmmsearch --cut_ga); QuickGO experimental-evidence annotations (ECO:0000269 and descendants), downloaded 2026-11-29.
- P_refplantnlr: RefPlantNLR v20200528 (415 experimentally validated NLRs; Kourelis et al. 2021; Zenodo 3936022, CC-BY-4.0).
- P_imm_exp: Swiss-Prot proteins with receptor architecture (NLR, LRR/LysM/lectin/other-ectodomain RLK, LRR-RLP, LysM-RLP, TIR-only) and experimental GO:0098542 (defense response to other organism) (n=54).
- N_dev: receptor-architecture Swiss-Prot proteins with experimental GO:0032502 (developmental process) and NO defense/immunity annotation of any evidence (GO text or "Plant defense" keyword) (n=68).
- N_gen: fixed random sample (seed 20261129) of 10,000 Swiss-Prot plant proteins with no receptor architecture and no defense annotation.
- N_gen_len: length-matched generic negatives: from N_gen, for each positive draw (without replacement, seed 20261129) one protein from the same length decile of the positive length distribution; size = number of positives.
- Exact-duplicate sequences: only the first occurrence kept (Swiss-Prot before RefPlantNLR).
- External positives (never used for any training or decision): PRGdb 4.0 reference resistance genes (152 cloned R genes; prgdb.org), restricted to sequences with <90% identity (MMseqs2, coverage 0.5) to any development/locked-test sequence.
- Arabidopsis proteome (E4 only): UniProt UP000006548, longest isoform per gene.

## Splits and test lock
- Identity clusters: MMseqs2 easy-cluster at 30% identity, coverage 0.5, sensitivity 7.5 (clu30); also 40/60/90% for sensitivity analysis.
- Locked test: 20% of clu30 clusters, stratified by label (P / N_dev / N_gen), chosen with seed 20261129 before any model training; file data/splits/locked_test_clusters.txt. Never used for tuning or method choices. Accessed only by `run_all.py --release --reason "..."`; each access logged in results/test_access_log.csv.
- Development set = remaining 80%. Protocols on development data: (i) random stratified 5-fold CV; (ii) cluster-disjoint 5-fold GroupKFold on clu30. Repeated with seeds 0-9 (fold assignment varies with seed).
- External set: PRGdb filtered as above; evaluated only in release runs.

## Methods compared (same features/splits; tuning budget: 20 random configurations per method via inner 3-fold cluster-disjoint CV on the training folds only, selection by AUROC)
1. PRGminer Phase I as released (no retraining) — E1/E4 only.
2. DPC-CNN retrained (PRGminer architecture re-implemented from its code: dipeptide composition 400-d input; Keras architecture translated to PyTorch).
3. CKSAAP (k-spaced amino-acid pairs, k=0..5) + SVM (RBF) — prPred-style.
4. AAC+DPC + random forest.
5. ESM2-8M (facebook/esm2_t6_8M_UR50D) mean-pooled embeddings + L2 logistic regression.
6. ESM2-35M (facebook/esm2_t12_35M_UR50D) mean-pooled embeddings + L2 logistic regression. Sequences longer than 1,022 residues: mean of embeddings over non-overlapping 1,022-residue windows.
7. BLAST nearest neighbour: score = max bitscore to a training positive minus max bitscore to a training negative (blastp, e-value 10).
8. Pfam-architecture rule: score = 1 if receptor architecture (as defined above), else 0 (no training).
9. Length-only logistic regression (shortcut control).

## Metrics
Primary (E1): false-positive rate (FPR) of PRGminer Phase I at its default decision (argmax) on N_dev, compared with FPR on N_gen and N_gen_len; 95% Wilson CIs; Fisher exact test N_dev vs N_gen.
Primary (E2): AUROC with positives vs each negative tier separately (N_gen, N_gen_len, N_dev), under random vs cluster-disjoint CV; mean ± SD over 10 seeds and 95% cluster-bootstrap CI (2,000 resamples of clu30 clusters) on pooled out-of-fold predictions.
Secondary: AUPRC, MCC and sensitivity at threshold 0.5, specificity per tier, Brier score/ECE (10 bins) for probabilistic models, inference time per 1,000 proteins, parameters.

## Statistical tests
- Unit of analysis: protein for FPR; cluster (clu30) for resampling. Paired comparisons between methods: cluster-bootstrap distribution of ΔAUROC on the same out-of-fold predictions (two-sided p = 2*min(P(Δ<=0), P(Δ>=0))). Protocol effects (random vs cluster CV): paired over seeds, Wilcoxon signed-rank on per-seed AUROC (n=10).
- Multiple comparisons: Holm correction within each family (E2 method comparisons per negative tier; E3).
- Significance level 0.05 after correction. Effect sizes reported as ΔAUROC with CI; FPR differences with Newcombe CI.

## Pre-specified outcomes
- H1 (E1) supported if PRGminer FPR on N_dev >= 0.50 AND FPR(N_dev) - FPR(N_gen) >= 0.30 with Fisher p < 0.05. Refuted if FPR(N_dev) <= FPR(N_gen) + 0.10.
- H2 (E2) supported if, for the composition-based learned models (2-4), AUROC vs N_dev under cluster-disjoint CV is >= 0.10 lower than AUROC vs N_gen under random CV.
- H3 (E2/RQ3) supported if the Pfam-architecture rule or BLAST-NN is within 0.02 AUROC of the best composition-based model vs N_gen under cluster-disjoint CV.
- RQ4 is exploratory in power (32 immune vs 68 developmental receptors in development data); "discrimination exists" only if the 95% cluster-bootstrap CI of the best model's AUROC excludes 0.5 on the locked test.
- Failure of the overall hypothesis: H1 refuted AND H2 not supported.

## Stopping rules / compute
All seeds are run; no early stopping on evaluation data; neural models use early stopping on an inner validation split of the training fold (patience 10, max 200 epochs).

## Deviations
(none yet)
- 2026-11-29 (before any model was trained or evaluated): the locked-test selection drew 20% of clu30 *clusters* per group, which put 39 of 68 N_dev proteins in the locked test because N_dev clusters are few and large. Replaced by a greedy draw of shuffled clusters (same seed) until ~20% of *proteins* per group is reached, skipping clusters that would exceed 1.5x the target. Justification: keep enough developmental receptors in the development set for E3; decided from counts only.
- 2026-11-30 (before any learned model was trained; only the untrained Pfam rule and the length-only model had run): compute-driven changes to the tuning protocol, applied identically to every learned method: (a) budget 8 configurations per method (not 20); (b) tuning done once per method x protocol by inner 3-fold CV of the same split type (seed 0) on all training-eligible development rows, and the chosen configuration fixed for all 10 seeds x 5 outer folds (instead of nested tuning inside each outer fold). This makes absolute estimates slightly optimistic for every method equally and does not touch locked-test or external rows. (c) BLAST-NN uses one precomputed all-vs-all blastp (e-value 10) within the development set; per fold only training-set subjects are considered. (d) DPC-CNN early stopping: max 60 epochs, patience 8, on a 10% validation split of the training fold.
- Note recorded with the first baseline outputs: N_gen is defined by the absence of receptor architecture, so the Pfam-architecture rule separates P from N_gen perfectly by construction. This is reported as a property of the published task formulation (PRGminer's negatives also lack R domains), not as a finding about the rule.
- 2026-11-30 (before any release run): release protocol made explicit. Each E2 method is refitted once on all training-eligible development rows (P + N_gen) with its cluster30-tuned configuration and scored on locked-test rows (tier AUROCs as in E2) and on the PRGdb external positives. External metric: sensitivity on PRGdb at the score threshold giving 95% specificity on locked-test N_gen (PRGminer: its own default threshold 0.5). E3 release: refit on the development E3 subset, AUROC on the locked E3 subset (expected n ~ 23; reported with cluster-bootstrap CI and treated as descriptive).
- 2026-11-30 POST-HOC (decided after seeing development E2 results; labelled exploratory in the manuscript): decomposition of the E2 N_dev AUROC into architecture-matched positives only (non-NLR immune receptors, n=29 in development, vs N_dev). Motivation: N_dev are receptor kinases/RLPs whereas most positives are NLRs, so the pre-registered P-vs-N_dev AUROC mixes an architecture contrast with the immune-vs-developmental contrast. The pre-registered metric is still reported unchanged.
- 2026-11-30 (before any DPC-CNN result): compute deviation for the retrained DPC-CNN only. Measured cost ~175 s per epoch on 4 CPU cores (50.6M parameters, dominated by the 97,792x512 dense layer), so tuning (8 configs) and 10 seeds x 2 protocols would need several hundred CPU-hours. DPC-CNN is therefore run with one fixed configuration (lr 1e-3, dropout 0.5; no tuning), max 10 epochs with patience 3, seed 0 only, both protocols (10 fits). Results are reported as single-seed with cluster-bootstrap CIs and flagged in the text; the released PRGminer model (E1) remains the primary evidence for this architecture.

## Amendment A1 — 2026-11-30 (after review round 1 of the manuscript; before any v2 run)
Reason: independent reviewers (REVIEW/review_R00-R04.md) found label errors, an analysis error and an under-reported pre-registered outcome. Changes, all decided before any v2 result was seen:
1. Labels (benchmark v2): QuickGO annotations with a NOT qualifier and expression-pattern evidence (IEP, ECO:0000270) are discarded; immune evidence = experimental annotations to GO:0006952 (defense response) or descendants; receptors with both experimental immune and developmental evidence form a separate class (D_dual) excluded from P and N_dev and reported descriptively; architecture uses the union of UniProt Pfam cross-references and hmmsearch hits, UniProt curated transmembrane annotation where available, and all RefPlantNLR entries are NLRs.
2. Locked test: every protein locked in v1 stays locked; new proteins in a v2 cluster containing a v1-locked protein are locked; remaining new clusters are drawn with the v1 procedure (seed 20261129). Code: src/rprot/splits.py.
3. Metrics: AUROC for any tier that is not present in every fold is computed within each outer fold that contains both classes and averaged with weights equal to the number of tier proteins in the fold (pooled out-of-fold AUROC across fold models is no longer used for tier comparisons). Uncertainty: paired cluster bootstrap (2,000 resamples; one-class resamples counted and reported); number of clusters reported per tier. Seed SD is reported only as optimisation variability.
4. Primary RQ4 contrast: subclass-matched immune vs developmental receptors within LRR-RLK and LRR-RLP. E3 adds a label-permutation null (500 permutations within subclass, model refitted each time, for length, random forest, ESM2 and BLAST) and a minimum-detectable-effect simulation; E3 is run under cluster-disjoint and random CV.
5. The RQ4 locked-test rule ("95% CI of the best model excludes 0.5") is reported as stated, together with its effective sample size; with fewer than 10 clusters the rule is reported but declared uninformative.
6. Tuning: nested (inner 3-fold of the same split type inside every outer training fold) for all learned methods with grids; untuned baselines listed as such.
7. External set: PRGdb 5.0 reference proteins (462) with <40% identity to any benchmark protein (primary) and <90% (sensitivity), identity from coverage-free best hits.
8. Secondary pre-registered analyses now computed and reported: 40/60/90% identity clustering sensitivity (fast methods), MCC, sensitivity/specificity, Brier score, ECE, Newcombe intervals, paired method comparisons with Holm, RQ5 implied precision.
9. A second release access to the locked test and external sets is made once after all v2 development runs; both accesses are reported.

## Amendment A2 — 2026-11-30 (before any v2 model run; replaces A1 item 2 and item 9)
Applying A1 item 2 to the re-clustered v2 benchmark moved 56 of 69 developmental receptors into the locked set (MMseqs2 cluster assignments changed with the corrected protein set and merged v1-locked proteins into large clusters), leaving 13 in development. A locked partition that is cluster-disjoint from development cannot keep both the v1-locked proteins locked and a usable development set. Decision:
1. v2 has no locked partition. All v2 estimates come from cluster-disjoint cross-validation (clu30, 5 folds x 10 seeds) with nested tuning over all labelled proteins; this is the primary analysis. The v1 locked partition was evaluated once (v1 release, logged) and its results are reported as v1 history only.
2. The untouched external set for v2 is the set of PRGdb 5.0 reference proteins that were not part of PRGdb 4.0 (never evaluated in v1) and have <40% identity (coverage-free best hit, MMseqs2) to any benchmark protein; it is evaluated once after all v2 development runs, with access logged.
3. The v1 locked-test proteins have been seen only through aggregate v1 metrics; no protein-level v1 locked result is used in any v2 decision.

## Amendment A3 — 2026-11-30 (before any v2 model run; compute)
1. Nested tuning (A1 item 6) uses 4 configurations per learned method (RF: max_features in {sqrt, 0.1} x min_samples_leaf in {1, 5}; SVM: C in {1, 10} x gamma in {scale, 1e-4}; ESM2-LR: C in {1e-3, 1e-2, 1e-1, 1}), inner 3-fold of the same split type inside every outer training fold, selection by AUROC of P vs N_gen.
2. The retrained DPC-CNN is dropped from v2: the code audit (R04-5) showed it does not reproduce the released PRGminer graph (batch normalisation, pooling, encoding), and the released PRGminer model is evaluated directly (E1). v1 DPC-CNN results remain in results/runs/E2 as history.
3. Protocols: cluster-disjoint (clu30) is primary; random CV is reported for comparison; 10 seeds each.

## Amendment A4 — 2026-11-30 (before the v2 external evaluation)
External metric procedure (v2 has no locked generic negatives): 20% of N_gen clu30 clusters (seed 20261129) are set aside as calibration negatives; every retrained method is refitted (nested-tuned configuration chosen by inner 3-fold cluster-disjoint CV) on all positives plus the remaining N_gen, the decision threshold is set at 95% specificity on the calibration negatives, and sensitivity is reported on the PRGdb 5.0 new reference proteins (<40% identity primary; <90% sensitivity) with Wilson intervals. The released PRGminer model is scored with its default threshold. One access, logged.

## Amendment A5 — 2026-11-30 (compute; before svm_cksaap v2 and E3 svm/blast were scored)
1. The RBF-SVM on CKSAAP features (O(n^2) in training size) trains on a fixed random subsample of 2,000 generic negatives (seed 20261129) together with all positives; all negatives are still scored. This affects only the SVM and only its N_gen training set; the random forest trains on all generic negatives. Documented because it is a per-method deviation, not "equal for all".
2. E3 label-permutation nulls use 200 permutations (from 500); the null quantiles are stable at 200 for the reported precision.

## Amendment A6 — 2026-11-30 (after review cycle 2; before re-running E3 permutations)
Reviewers noted the E3 permutation p-values were single-seed and used mixed permutation counts (200 vs 500), so the smallest achievable p differed across methods and the Holm family mixed resolutions. All E3 label-permutation nulls are re-run with 2,000 permutations for every method on the fixed seed-0 fold split; the observed statistic compared to the null is the seed-0 fold-weighted AUROC (obs_seed0), reported alongside the 10-seed mean as a stability check. This only changes p-value resolution, not the design.

## Amendment A7 — 2026-12-01 (after review batch 2: R05, R11, R12; before any E5 run and before the A6 E3 re-run completes)
Context. R11-1 (FATAL) asked for either a larger matched immune/non-immune receptor set or a consequence of the labelling problem that is not already entailed by PRGminer's documented class scheme. A check of every Viridiplantae protein with experimental (non-IEP, non-NOT) GO annotation for development (GO:0032502), reproduction (GO:0022414), response to abiotic stimulus (GO:0009628), hormone response/signalling (GO:0009725, GO:0009755) or symbiosis (GO:0009877, GO:0036377, GO:0009609, GO:0009610), including unreviewed UniProtKB entries, added at most ~10 receptor-architecture proteins without any defence annotation (counts in STATE/DECISIONS.md, 2026-12-01). The matched set cannot be enlarged materially with experimental labels, so E3 stays as designed and is reported as underpowered. Two changes follow.
1. E3 inference (R11-2, R05-1). The multiple-comparison family is all 12 E3 tests actually run (6 methods x 2 protocols), Holm-corrected. A positive E3 claim for a method requires both (a) Holm-adjusted p < 0.05 in this 12-test family and (b) the seed-0 AUROC with the largest clu30 cluster removed (drop_dominant) exceeding that method's null 95th percentile. Otherwise E3 is reported as "no robust evidence of separation", with the minimum detectable AUROC.
2. New experiment E5 (proteome consequence across crops; RQ5 extension). Reference proteomes from UniProt (one protein per gene where UniProt provides it; proteome IDs and release recorded) for rice (Oryza sativa japonica), maize, tomato, potato and soybean, plus Arabidopsis (E4). For each: (i) receptor architecture with the same Pfam 39.0 subset and hydropathy transmembrane rule used for unlabelled proteins (no curated transmembrane flags, applied to Arabidopsis as well for comparability); (ii) released PRGminer Phase I call at its default threshold; (iii) nearest characterised homolog: BLASTp of every protein against the labelled receptors (P_imm_exp, P_refplantnlr, N_dev, D_dual), best hit by bitscore with >= 40% identity and >= 50% query and subject coverage (sensitivity: 30% and 60% identity). Primary outcome per species: among PRGminer calls with a characterised homolog, the fraction whose nearest characterised homolog is developmental-only (N_dev), with Wilson 95% intervals; secondary: fraction of calls that are non-NLR receptor or cytoplasmic-kinase architecture; fraction of calls with no characterised homolog; the same quantities for the NLR-only Pfam rule. E5 is descriptive (no hypothesis test); it uses no labelled benchmark evaluation and no external-set access. Proteomes are application data, not test sets.

## Amendment A8 — 2026-12-01 (after the A6 BLAST E3 run; before any refit-without-dominant-cluster run)
The A7 criterion's drop_dominant statistic (as implemented in e3v2.py since commit 6b407fc) removes the dominant cluster's predictions from the seed-0 out-of-fold scores, but the remaining proteins were still scored by models trained with that cluster. Reviewer R05 additionally refitted without the cluster (AUROC 0.616, p 0.259). Both are reported. Sensitivity analysis S-A8 (labelled as sensitivity, not as the A7 criterion): remove the largest clu30 cluster from the E3 subset entirely, rerun the identical E3 design (cluster-disjoint and random 5-fold x 10 seeds, nested tuning, 2,000 within-subclass permutations on seed 0) for all six methods, and Holm-correct within this 12-test family. The A7 verdict is reported as pre-specified; S-A8 is reported beside it and governs the wording of how far the signal generalises beyond the dominant receptor family.

## Date correction note — 2026-12-02 (R03-11, V2-17; no change to any rule)
The Git commit timestamps (UTC) are authoritative. Deviations labelled "2026-11-30" above were committed earlier: the tuning-protocol deviation and the N_gen note in 1bbb0c8 (2026-11-29 22:32 UTC), the release-protocol deviation in fc3e4f0 (22:39 UTC), and the post-hoc architecture decomposition in 650c776 (23:16 UTC). The DPC-CNN compute deviation is a3bbfe0 (2026-11-30 02:21 UTC). The pre-registration itself is b738228 (2026-11-29 22:25 UTC), before the first model output (1bbb0c8). Amendments A6, A7 and A8 were written after some revised results were known and are reported as non-blind in the manuscript (Methods, Revisions after review). Verifying these timestamps requires a full clone (`git fetch --unshallow`).

## Deviations note — 2026-12-02 (verifier cycle 3: V3-1, V3-2; no change to any rule)
1. E5 exploratory outcomes (V3-1): the share of developmental-nearest calls restricted to cell-surface receptor architecture, and the AUROC of PRGminer's score between immune-nearest and developmental-nearest cell-surface calls, are not A7 outcomes. They were added (commit 9ef0d42) after the first E5 species had been analysed (3d18022) and are reported as exploratory.
2. E2 cluster bootstrap (V3-2): until 2026-12-02 scripts/compute_statistics_v2.py used 1,000 resamples instead of the pre-registered 2,000; it now uses 2,000, as A1 item 3 specifies. The bootstrap has always used the seed-0 out-of-fold predictions with folds held fixed; this is now stated in Methods and in Supplementary Table S7.
3. E3 strata (R04-3): LRR-RLK-only AUROC and a length-matched pair concordance (pairs within a test fold differing by <=10% in length), computed from the existing seed-0 E3 out-of-fold scores by scripts/e3_strata.py, were added after all E3 results except the random forest were known. They are post hoc and descriptive (no permutation test).
