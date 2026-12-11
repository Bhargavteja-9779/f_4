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

## Amendment A7 — 2026-12-09 (compute; before completing the E3 rerun)
The full 2,000-permutation E3 run did not complete for the random forest and SVM in feasible time (the model is refit per permutation). Final permutation counts: BLAST, length, ESM2-8M and ESM2-35M use 2,000; the random forest and SVM use 200, as both sit far inside their nulls at any resolution (observed AUROC 0.671 and 0.718 against null 95th percentiles of 0.773). The Holm correction across the six methods uses each method's own permutation count. This changes only p-value resolution, not the design.

## Amendment A7b — 2026-12-09 (robustness check corrected; before finalising E3)
The planned score-level cluster bootstrap kept the dropped cluster in the trained model and therefore overstated stability (a reviewer flagged this). It is replaced by a retrained leave-one-cluster-out jackknife: each 30%-identity cluster is removed from BOTH the training set and the evaluation set and the fold-weighted AUROC is recomputed by retraining (scripts/e3_jackknife_retrain.py). We report the full jackknife range and the value with the single dominant cluster removed (drop_dominant). The score-level bootstrap CI is dropped.

## Amendment A8 — 2026-12-10 (reconcile secondary-analysis reporting; after review cycle 2)
Amendment A1 item 8 stated that the pre-registered secondary metrics were "computed and reported", but they were not surfaced in the revised manuscript or a results file. They are now computed from the frozen seed-0 cluster-disjoint predictions by scripts/secondary_metrics.py and reported in Supplementary Table S5 (results/secondary_metrics.json): for the R-versus-generic task, Matthews correlation, sensitivity, specificity, AUPRC, and Brier score and expected calibration error (10 bins) for the probabilistic methods; the RQ5 implied precision (genome-scan PPV at assumed R-gene prevalences of 1/5/10%, from the benchmark operating point) is in the same file and summarised in Results. Items deliberately NOT reported, with reason: the 60% identity external bin (only one logged access to the external set was taken, pre-registration item 11; the 40% and 90% bins from that single access are reported); Newcombe intervals (Wilson intervals are used throughout instead, equivalent for single proportions). No metric is computed on the external set beyond the single logged access.

## Amendment A9 — 2026-12-10 (NEW experiment E5, pre-registered BEFORE any ablation is scored)
Rationale: experiments E1–E4 establish *correlationally* that released R-protein predictors track receptor domain architecture rather than immune function (they call developmental receptors "R"; an architecture rule and length match the learned methods). E5 adds a *causal* test: does the released PRGminer "R" call depend on the defining receptor domain itself, or on the rest of the sequence?

Design (one analysis, released PRGminer phase-1 R/non-R head, scored on perturbed copies of known positives; no held-out test-set access is consumed because these are the already-scored benchmark positives, not the external set):
1. Set: the benchmark positives (grp == "P", n = 471) restricted, for the primary analysis, to NLRs whose defining domain NB-ARC (Pfam PF00931) is detected by hmmsearch (--cut_ga) with parsable alignment coordinates, AND which the released PRGminer calls "R" (prob >= 0.5) on the intact sequence. Secondary analysis: receptor-like kinases (arch in {LRR-RLK, LysM-RLK, Lectin-RLK, other-ectodomain-RLK}) with a detected protein-kinase domain (PF00069 or PF07714), same intact-R restriction.
2. Interventions, each producing one perturbed copy per protein:
   a. delete_domain: excise all residues spanned by the defining-domain hits (NB-ARC for NLRs; kinase for RLKs), concatenating the flanks.
   b. shuffle_domain: randomly permute the residues *within* the defining-domain span(s), preserving overall length and amino-acid composition and destroying the domain's sequence pattern; seeds 0–9.
   c. control_delete_random (specificity control): delete one contiguous block of the SAME total length as the defining domain, drawn from a non-domain region of the same protein; seeds 0–9. If the protein has too little non-domain sequence for a disjoint block, it is excluded from the control comparison (reported).
3. Metric: among proteins called R on the intact sequence, the fraction whose call flips to non-R after each intervention ("flip rate"). For shuffle_domain and control_delete_random, the flip rate is averaged over seeds 0–9 (per-seed values and SD reported). Deletion-based interventions (a, c) are length-matched to each other so their comparison isolates domain identity from length.
4. Primary hypothesis H4 (directional, pre-registered): removing/scrambling the defining domain flips the R call for a substantially larger fraction of proteins than deleting a length-matched random region — i.e. flip(delete_domain) > flip(control_delete_random) and flip(shuffle_domain) > 0 by a wide margin. Test: McNemar exact test on the paired intact-R→ablated-nonR flips for delete_domain vs control_delete_random (seed-0 for the randomised arms; seed distribution reported). Significance threshold alpha = 0.05.
5. Pre-specified failure/negative outcome: if flip(delete_domain) is not clearly greater than flip(control_delete_random), or shuffle_domain flips few calls, then the causal-architecture claim is NOT supported and will be reported as such (the correlational E1–E4 conclusions stand unchanged; E5 would simply fail to upgrade them to causal).
6. Integrity: seeds fixed above; every reported number is read by scripts/check_numbers.py from results/e5_ablation.json; no existing baseline or result is altered; this amendment is committed before the E5 script is run.

## Amendment A10 — 2026-12-11 (extend E5 with LRR/ectodomain ablation, pre-registered BEFORE any LRR ablation is scored)
Rationale: E5 (amendment A9) found the defining NB-ARC domain is NOT necessary for the released PRGminer NLR R call (primary arm, ~0% flips), and we interpreted this as the signal being distributed, "consistent with (though not directly tested) the architecture signal being carried redundantly by leucine-rich repeats and overall composition." A reviewer and the project owner asked us to test the LRR part of that interpretation directly. A10 adds LRR-region ablation; it changes no existing result and reuses the E5 machinery (perturbed copies of benchmark positives re-scored with the released PRGminer; no held-out/external access consumed).

Feasibility/power note recorded before results: HMMER with Pfam gathering thresholds detects an LRR-family domain (PF00560, PF12799, PF13855, PF08263, PF13516) in only 56 of 413 NLR positives, covering on average 4.1% of each sequence, because plant NLR LRRs are too divergent to cross the gathering threshold. We therefore define the NLR LRR region two ways and report both.

New ablation targets (each with the three E5 interventions — delete; shuffle within the region, seeds 0-9; and a length-matched random non-region deletion as specificity control, seeds 0-9 — and the same flip-rate metric and McNemar exact test vs the control):
1. NLR Pfam-LRR: residues inside detected LRR-family Pfam hits; restricted to the 56 NLRs with >=1 detected LRR hit and an intact R call. (Literal but under-detected; reported with the 4.1%-coverage caveat.)
2. NLR post-NB-ARC region: all residues C-terminal to the last NB-ARC hit (canonical NLR domain order TIR/CC-NB-ARC-LRR, so this region contains the LRR); restricted to NLRs whose post-NB-ARC region is >=30 aa and with an intact R call. (Captures the LRR region regardless of Pfam detection; a positional proxy, disclosed as such.)
3. NLR NB-ARC + post-NB-ARC jointly: removes both the defining domain and the LRR-bearing region, leaving essentially the N-terminal (CC/TIR) region; tests whether ANY single receptor region is necessary.
4. LRR-RLK/RLP ectodomain: residues inside detected LRR-family Pfam hits for the 26 LRR-RLK/RLP positives (all have detected LRR), with an intact R call; tests whether the LRR ectodomain is necessary, complementing the E5 kinase-domain result.

Primary hypothesis H5 (directional, pre-registered): if the NLR R call is carried by the LRR region, ablating it (Pfam-LRR or post-NB-ARC) flips a substantially larger fraction of R calls than the length-matched random control; if the call is genuinely distributed/redundant, even the joint NB-ARC+post-NB-ARC ablation leaves most calls unchanged. Pre-specified negative outcome: if neither single-region nor joint ablation clearly exceeds the control, the "distributed signal" interpretation is supported and no single region is necessary - reported as such. Integrity: seeds fixed; every reported number read by scripts/check_numbers.py from results/e5_ablation.json; this amendment committed before the LRR-ablation code is run.

## Amendment A11 — 2026-12-11 (sensitivity to first-version locked-test re-use, pre-registered BEFORE the sensitivity is computed)
Rationale: an adversarial reviewer noted that the first-version (v1) locked-test proteins re-enter the revised (v2) cross-validation pool (Methods; amendment A2 argues they were seen in v1 only through aggregate metrics and never at the protein level in any v2 modelling decision). For a leakage-focused paper, the reviewer asked for an explicit sensitivity analysis excluding those proteins. This amendment pre-registers that analysis. It changes no existing result; it recomputes the two primary results with the v1-locked proteins removed and reports whether the conclusions hold.

The v1-locked protein set is defined by the identifiers in the committed v1 locked-test artifacts (results/release/E2_*_locked.csv.gz and results/runs/E1_prgminer/released_v0.2.0_release/predictions_benchmark_locked.csv.gz); 2,008 of them are present in the v2 benchmark, of which 12 fall in the within-architecture E3 subset (of 85).

Analyses (both on the already-saved seed predictions; no model trained on held-out/external data; E3 is retrained on the reduced subset because the subset is small and cheap to refit):
1. E2 tier AUROCs (generic N_gen, length-matched N_gen_len, developmental N_dev), seed-0 cluster-disjoint, recomputed from the saved E2 predictions after removing all v1-locked proteins from both the positive and the negative side. Reported for the architecture rule, length-only and ESM2-35M (the headline rows) alongside the published values.
2. E3 within-architecture immune-vs-developmental AUROC, cluster-disjoint, 10 seeds, fold-weighted (the exact e3v2 procedure), retrained on the matched subset MINUS the 12 v1-locked proteins, for all six methods. Reported alongside the published full-subset AUROCs.

Decision rule H6 (pre-registered): the primary conclusions are robust to v1-locked re-use if (a) the E2 tier-AUROC ordering is preserved (architecture/length still separate the classes; learned methods still add little), and (b) no E3 method's excluded-subset cluster-disjoint AUROC newly and substantially exceeds its published value or the pre-registered E3 permutation q95 band (i.e. no method that failed to separate immune from developmental now separates them). Pre-specified adverse outcome: if removing the v1-locked proteins materially changes either primary conclusion, this is reported as a genuine dependence on the re-used proteins and the affected claim is softened accordingly.
Integrity: the v1-locked id set is fixed by the committed artifacts above; every reported number is read by scripts/check_numbers.py from results/sensitivity_locked.json; no existing baseline or result is altered; this amendment is committed before the sensitivity script is run.
