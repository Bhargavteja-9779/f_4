# Review R04: ML methodology and code audit (round 4)

Reviewer: R04, ML methodologist and code auditor. Default stance: reject unless the paper proves otherwise.

Materials read: manuscript/manuscript.md, experiments/PREREGISTRATION.md, data/LEAKAGE_AUDIT.md, tables/*.csv, supplementary/*.csv, results/statistics.json, results/test_access_log.csv, src/rprot/*.py, run_all.py, scripts/*.py, and the PRGminer code and TFLite graph under external/PRGminer. I did not read STATE/, benchmark/ or any earlier review or response.

Checks I ran in a scratch directory (read-only; I trained no models; I used no locked-test or external data beyond existing result files):
(a) I loaded the released Phase I TFLite graph with ai_edge_litert and listed its tensors and ops.
(b) I compared PRGminer's `utils.DPC` with `features.dpc` on 300 development sequences.
(c) I recomputed E2 and E3 AUROCs from the saved out-of-fold predictions, both pooled and averaged per fold.
(d) I measured cross-fold identity in the saved development all-vs-all BLAST table.
(e) I counted the sub-architecture composition of the "matched" and E3 sets.
(f) I read the PRGdb-vs-benchmark MMseqs2 table.

## Summary of the submission

The paper evaluates the released PRGminer model, and retrained composition, ESM2, BLAST, Pfam-rule and length predictors, against three negative tiers (generic, length-matched, developmental receptors N_dev), under random and clu30-disjoint 5-fold CV with ten seeds. It adds a locked test set and a PRGdb external set. The central claims are:
- composition models "lose their ability to reject developmental receptors once close homologs are removed" (H2);
- against architecture-matched developmental receptors "no method was better than chance (AUROC 0.28–0.53)";
- immune and developmental receptors "are not separable" (E3).

## Overall assessment

The released-PRGminer result (E1: 67/68 N_dev called R) is simple and the code that produces it is correct. I checked the label index (`pr1[:, 0]` is "Rgene" per the manifest), the encoding (PRGminer's own DPC) and the 0.5 threshold. I also found no test-fold leakage in the training loops, the BLAST-NN scoring or the early stopping. The locked test was accessed in one logged run after the development milestone (commit 30f680a; the release commits follow it), and the code did not change before the release.

The quantitative claims built on E2 and E3, however, are not robust to the way the code aggregates predictions. The headline H2 effect for the prPred-style SVM disappears when AUROC is computed within folds instead of on scores pooled across fold-specific models. The "below chance" architecture-matched values also rise to about 0.66 for ESM2-35M and BLAST. The "matched" comparison is not matched in sub-architecture. The N_dev tier rests on 9 identity clusters, one of which holds 30 of the 57 proteins. The tuning protocol is described as fair to all methods, but four methods are untuned and E3 selection is done on the evaluation rows. The DPC-CNN is not a faithful re-implementation of the released graph. Several Methods statements contradict the code. I count 5 MAJOR, 7 MODERATE and 4 MINOR issues.

## Issues

### R04-1 (MAJOR): E2 cluster-disjoint N_dev and matched AUROCs are artefacts of pooling scores across fold-specific models

**Location:** src/rprot/e2_cv.py:52-57 (`tier_metrics` computes one AUROC over the concatenated out-of-fold scores of 5 different models); scripts/compute_statistics.py:185-188 and :201 (pooled, seed-averaged scores); manuscript L15 (Abstract), L83, L85, L101; Table 3; Figure 3C–D.

**Evidence.** I recomputed AUROC on the saved predictions (results/runs/E2/*/*/*/seed_*/predictions.csv.gz), averaging over folds that contain both classes and over seeds.

| Method, tier (cluster30) | pooled (reported) | per-fold |
|---|---|---|
| SVM vs N_dev | 0.520 | 0.724 |
| RF vs N_dev | 0.846 | 0.904 |
| length-only vs N_dev | 0.699 | 0.840 |
| DPC-CNN vs N_dev | 0.703 | 0.782 |
| ESM2-8M vs N_dev | 0.931 | 0.928 |
| matched non-NLR vs N_dev, ESM2-35M | 0.532 | 0.661 |
| matched, BLAST | 0.496 | 0.656 |
| matched, ESM2-8M | 0.512 | 0.575 |
| matched, SVM | 0.347 | 0.480 |
| matched, RF | 0.330 | 0.462 |

Under random CV, pooled and per-fold values agree to 0.003 for every method (SVM 0.665 vs 0.664; RF 0.913 vs 0.914). The discrepancy therefore comes from the cluster-disjoint fold structure. N_dev sits in 9 clusters, and one fold receives the 30-member cluster Q9LYN8 together with its 5 positives. Uncalibrated SVM decision values and BLAST bit-score differences are then pooled across models with different offsets. With per-fold aggregation, the SVM does not drop from random to cluster-disjoint at all (0.664 to 0.724). The pre-registered H2 contrast (AUROC vs N_gen under random CV minus AUROC vs N_dev under cluster30) still exceeds 0.10 for the SVM (0.998 − 0.724), but only because the tier changes, not the protocol. So the sentence "lost most of their apparent ability to reject developmental receptors once close homologs were removed from the training folds" (L101) is not supported. The pre-registration says "pooled out-of-fold predictions" only for the bootstrap CI; the per-seed values in Table 3 are also pooled.

**Why it matters.** The protocol effect (L83, Wilcoxon p 0.012) and the "no method better than chance" headline (L15, L85) change qualitatively under an equally defensible aggregation. Neither estimator is clean here: per-fold AUROC overweights within-cluster pairs. The conclusion is therefore not identified by these data.

**Fix.** For every N_dev and matched cell, report pooled and fold-averaged AUROC side by side. Calibrate scores inside each training fold before pooling (Platt or isotonic on an inner split), or rank-normalise per fold against that fold's N_gen test scores. Add a leave-one-N_dev-cluster-out sensitivity analysis. Rewrite H2 and the matched-architecture claims to state the dependence. Needs a new experiment: yes (mostly reanalysis of saved predictions; calibration needs refits).

### R04-2 (MAJOR): Effective sample size of the N_dev tier is 9 clusters, but uncertainty is reported as seed SD and as a Wilcoxon test over seeds

**Location:** scripts/compute_statistics.py:210-217; manuscript L61, L83; Table 3 (± SD).

**Evidence.**
- The 57 development N_dev fall in 9 clu30 clusters (30, 11, 6, 3, 2, 2, 1, 1, 1). The 29 non-NLR positives also fall in about 11 clusters.
- The Wilcoxon test pairs seed i of the random protocol with seed i of cluster30, although the fold structures are unrelated. With n = 10 the smallest exact two-sided p is 0.00195, and Holm over the 6 testable methods gives 6 × 0.00195 = 0.0117. That is exactly the reported "Holm-adjusted p 0.012" for SVM, RF and BLAST (statistics.json, E2_protocol_effect_N_dev).
- The test therefore only says that the ordering is consistent across re-partitions of the same data. Seed SDs of 0.003–0.02 describe partition noise, not sampling uncertainty.
- The bootstrap is computed on scores averaged over 10 seeds, which is an ensemble of 50 models, not the performance of one model.

**Why it matters.** Readers will take ± 0.007 and p = 0.012 as evidence of precision. One cluster holds 53% of the N_dev proteins.

**Fix.**
- Report the number of clusters per tier in Table 3.
- Replace the over-seeds Wilcoxon test with a cluster-bootstrap (or cluster-jackknife) CI of the random-minus-cluster30 difference on N_dev clusters.
- Show per-cluster AUROC contributions.
- State in the text that the seed SD is not a sampling interval.

Needs a new experiment: no (reanalysis).

### R04-3 (MAJOR): The "architecture-matched" E2 decomposition and the E3 contrast are not matched in sub-architecture or length

**Location:** scripts/compute_statistics.py:185 (`nnP = P & arch != "NLR"`); src/rprot/e3.py:10; manuscript L55 ("share an architecture"), L85 ("so that both classes share architecture"), L89; Figure 3D, Figure 5.

**Evidence.**
- Development non-NLR positives (n = 29): 12 LRR-RLK, 7 LRR-RLP, 4 LysM-RLK, 3 Lectin-RLK, 3 TIR-only. One of the TIR-only proteins is a RefPlantNLR entry without a detected NB-ARC.
- Development N_dev (n = 57): 44 LRR-RLK, 9 other-ectodomain-RLK, 3 LRR-RLP, 1 Lectin-RLK. There are no LysM or TIR-only proteins.
- In E3, a trivial rule "no kinase domain → immune" gives AUROC 0.634 on the E3 set. Median length is 670 (immune) vs 966 (developmental), and in-sample AUROC of −length is 0.706.
- The below-chance values in Figure 3D (length-only 0.284, RF 0.330) are what this composition predicts: models trained on NLR-dominated positives score long kinase-containing LRR-RLKs higher than RLPs, LysM-RLKs and TIR-only proteins. They do not show that "developmental receptors received higher R scores than immune receptors of the same architecture" (L85).
- Restricted to LRR-RLK only (12 vs 44), cluster30 AUROCs were: ESM2-35M 0.639, ESM2-8M 0.570, BLAST 0.550, RF 0.362, SVM 0.296, length 0.348.

**Why it matters.** The paper's key conceptual claim is "architecture, not function". The matched analysis is confounded by architecture subclasses and by length, which are exactly the shortcuts the paper sets out to remove.

**Fix.**
- Stratify the matched and E3 analyses by sub-architecture (at minimum LRR-RLK only), and exclude TIR-only from "receptor" contrasts.
- Add a sub-architecture rule baseline (one-hot architecture class plus logistic regression) to E3.
- Report length-matched E3, and reword L55, L85 and L89.

Needs a new experiment: yes (reanalysis plus a small E3 rerun).

### R04-4 (MAJOR): The tuning protocol is non-nested and unequal across methods, contradicting "same budget" and "affects all methods equally"

**Location:** src/rprot/e2_cv.py:59-69 and :76-79 (tuning on all training-eligible development rows, then the same rows used for outer CV); src/rprot/e3.py:22-32 (E3 tuning on the full E3 set that is then cross-validated); src/rprot/models.py:23-30 (`length_lr` and `dpccnn` have 1 configuration; BLAST and Pfam have none); manuscript L51 ("Each learned method had the same budget of eight hyperparameter configurations"), L55 ("with the same tuning budget"), L67(ii) ("this affects all methods equally").

**Evidence.**
- Every outer test fold was part of the data used to select the configuration.
- In E2 the spread of the inner-CV AUROC across the grid was at most 0.007 (tuning.json), and the objective was P vs N_gen only. N_dev was never used for selection, which I confirmed. The E2 bias is therefore small.
- In E3 the spread was large: ESM2-35M 0.347–0.565, SVM 0.296–0.471, RF 0.283–0.370, ESM2-8M 0.334–0.455. The configuration was picked by AUROC on the same 85 proteins (15 clusters) that produce the reported pooled 0.666.
- The E3 comparison "ESM2-35M reached the same value as length alone" (L89, L109) therefore sets a method selected on the evaluation rows against an untuned one.
- Most inner AUROCs being below 0.5 is a further sign of the fold-composition artefact in R04-1.

**Why it matters.** The fairness statement is false as written, and the E3 numbers for tuned methods are optimistically biased by an unknown amount.

**Fix.**
- Run nested tuning for E3 (cheap) and for the sklearn methods in E2.
- Report inner-CV grid results in Supplementary Table S1, which currently lists only the chosen configuration.
- Correct L51, L55 and L67(ii) to say that length, BLAST, Pfam and DPC-CNN are untuned.

Needs a new experiment: yes.

### R04-5 (MODERATE): The retrained DPC-CNN is not the PRGminer architecture or encoding

**Location:** src/rprot/models.py:32-41 (docstring and `_net`); src/rprot/features.py:4 and :10-18; src/rprot/e2_cv.py:17; manuscript L51 ("a re-implementation of the PRGminer architecture read from its released model graph"), L67(iv) ("50.6 million parameters"); PREREGISTRATION ("Keras architecture translated to PyTorch").

**Evidence.**
- *Missing BatchNorm and pooling layers.* The released graph (prgminer_phase1.tflite) contains `batch_normalization_6` after conv1 and `batch_normalization_7` after conv2 (MUL/ADD ops 19–20 and 24–25), plus two MAX_POOL_2D ops (pool size 1). The re-implementation has neither. It adds two Dropout layers, which an inference graph cannot reveal.
- *Different feature order.* PRGminer's DPC uses the residue order ARNDCEQGHILKMFPSTWYV (external/PRGminer/PRGminer/utils.py:44); `features.dpc` uses alphabetical ACDEF… order. A 1-D convolution with kernel 4 over the 400-vector sees different neighbouring features under the two orderings, so the model is different.
- *Different counting.* PRGminer counts with `str.count` (non-overlapping) and rounds to 2 decimals (utils.py:112-113); `features.cksaap` counts overlapping pairs. After reordering, the per-feature difference on 300 development sequences was a median max-abs of 0.27 and a maximum of 4.0 percentage points.
- *Parameter count.* The parameter count is 50,727,042, not 50.6 million.
- *Training budget not logged.* Training is capped at 10 epochs on one seed, and the number of epochs actually used is not saved (models.py:60 stores the last epoch, not the best, and nothing writes it).

**Why it matters.** The retrained-DPC-CNN rows in Table 3 and Table 5 are presented as "PRGminer architecture, retrained". Readers will compare them with the released model (E1).

**Fix.**
- Use PRGminer's `utils.DPC` (order, counting and rounding) as input.
- Add BatchNorm at the graph positions.
- Log the epochs used and the validation curves.
- Otherwise rename the model "DPC-CNN inspired by PRGminer" and state the differences.
- Correct the parameter count.

Needs a new experiment: yes.

### R04-6 (MAJOR): The pre-registered RQ4 decision rule was met on the locked test but is reported as "not separable", and the locked bootstrap CIs rest on 5 clusters

**Location:** experiments/PREREGISTRATION.md ("discrimination exists only if the 95% cluster-bootstrap CI of the best model's AUROC excludes 0.5 on the locked test"); manuscript L87 (heading), L89 ("We read these locked-test values as descriptive, as pre-registered"), title; supplementary/tableS3_e3_locked.csv; src/rprot/stats.py:18-21.

**Evidence.**
- Locked E3: ESM2-35M 0.909 (0.676–1.000) and BLAST 0.803 (0.712–0.955). Both intervals exclude 0.5, so the pre-registered criterion for "discrimination exists" is satisfied.
- The later "treated as descriptive" note in the deviations does not withdraw the decision rule, and the manuscript does not mention that the criterion was met.
- The locked E3 subset has 6 vs 11 proteins in 5 clusters. A cluster bootstrap over 5 units has very few distinct resamples.
- stats.py:20 silently drops resamples that contain one class, so the intervals are conditional and the number of valid resamples is not reported. This also applies to the development E3 bootstrap (15 clusters).

**Why it matters.** Reporting a met pre-registered criterion as a negative is selective framing, whatever the reason for distrusting it.

**Fix.**
- State explicitly that the pre-registered RQ4 criterion was met by ESM2-35M and BLAST.
- Explain why a 5-cluster bootstrap cannot support or refute it.
- Report the number of valid resamples.
- Temper the heading of L87 and the title ("not immune function") accordingly.

Needs a new experiment: no.

### R04-7 (MODERATE): run_all.py does not reproduce every result, table and figure, and quick mode does not exercise every code path

**Location:** run_all.py:4 and :17-22; src/rprot/quick.py:12; requirements.txt; src/rprot/features.py:31; manuscript L71.

**Evidence.**
- run_all.py runs `prgminer_eval`, `blast_prep` and `e2_cv`, and optionally `release`. It never runs E3 (`e3.run`), scripts/compute_statistics.py, make_tables.py, make_figures.py or render_manuscript.py.
- `release.run` reads results/runs/E3/*/tuning.json (release.py:54), so on a clean checkout `run_all.py --release` fails unless E3 was run by hand.
- The docstring says the full mode runs "E1-dev, E2, E3".
- Quick mode skips blast_nn, esm35m_lr, E3, release and statistics.
- torch is missing from requirements.txt (it is installed only in setup_env.sh).
- The ESM2 Hugging Face checkpoints are loaded without a pinned revision.

**Fix.**
- Make run_all.py call `e3.run` and the statistics, table, figure and render scripts, and extend quick mode to the remaining paths.
- Pin the ESM revisions and add torch to requirements.txt.

Needs a new experiment: no.

### R04-8 (MODERATE): The locked-test split cannot be regenerated, and the cross-partition identity audit cited in LEAKAGE_AUDIT.md does not exist

**Location:** data/splits/locked_test_clusters.txt (committed in 911e75a with no generating code; `grep locked_test_clusters` finds only the reader at src/rprot/sets.py:27); data/LEAKAGE_AUDIT.md lines on clu40/60/90 and scripts/leakage_audit.py:12, which cite results/audit/cross_partition_identity.json; manuscript L47.

**Evidence.**
- The "greedy draw of shuffled clusters (seed 20261129) until ~20% of proteins per group, skipping clusters >1.5× target" exists only as prose.
- The realised locked fractions are P 23.2%, N_gen 20.0% and N_dev 16.2%; there is no code to check them against.
- results/audit/ does not exist.

**Fix.**
- Commit the split-generating function and a test that regenerates the file byte for byte.
- Generate the cross-partition identity file, or remove the claim.

Needs a new experiment: no.

### R04-9 (MODERATE): "Cluster-disjoint at 30%" does not mean that test proteins share less than 30% identity with training proteins

**Location:** src/rprot/build_sets.py:143 (MMseqs2 cluster-mode 0, -c 0.5); src/rprot/e2_cv.py:26; PREREGISTRATION hypothesis (c) ("test proteins share <30% identity with training proteins"); manuscript L47, L101, L111.

**Evidence.**
- I used the saved development all-vs-all BLAST (data/interim/dev_allvsall.blastp.tsv) with the seed-0 cluster30 folds. For each test protein I took its hits to training-fold P or N_gen proteins with E < 1e-5 and alignment length ≥ 50% of the query.
- 71% of positives, 86% of N_dev and 15% of N_gen have such a hit at ≥ 30% local identity.
- At ≥ 50% identity the figures are 2.3% of positives, 10.5% of N_dev and 2.4% of N_gen. At ≥ 70% they are 0%, 1.8% and 1.2%.
- Set-cover clustering bounds identity to the cluster representative, not between clusters.

**Fix.**
- Report the closest-training-identity distribution per tier and fold.
- Stratify AUROC by closest identity (for example < 30, 30–50 and > 50%; real_reviewer_patterns item 11).
- Describe the split as "MMseqs2 30% clusters held out" rather than "< 30% identity".

Needs a new experiment: no (reanalysis).

### R04-10 (MODERATE): N_gen_len is not "one negative per positive", and its bin edges use locked positives

**Location:** src/rprot/sets.py:29-38; manuscript L39; PREREGISTRATION ("size = number of positives").

**Evidence.**
- Development N_gen_len has 251 proteins for 308 positives, and the locked set has 75 for 93. The top length deciles lack enough long N_gen candidates (`min(k, len(cand))`, sets.py:38), so the longest positives are under-matched.
- The decile edges (sets.py:32) are computed from all positives, including locked ones, which contradicts the comment "within the same partition". The effect is negligible, but it is a locked-to-development information flow in data construction.

**Fix.**
- Report the actual sizes and a two-sample test of the matched length distributions.
- Match with finer bins or with replacement so that n equals the number of positives.
- Compute edges per partition.

Needs a new experiment: yes (cheap rerun of tier metrics).

### R04-11 (MODERATE): Pre-registered secondary outcomes and E3 multiplicity correction are missing

**Location:** src/rprot/e2_cv.py:52-57 (AUROC and AUPRC only); scripts/compute_statistics.py:218-228 (no E3 paired tests or Holm); PREREGISTRATION "Secondary" and "Multiple comparisons"; manuscript L61.

**Evidence.**
- The pre-registration lists MCC, sensitivity at 0.5, specificity per tier, Brier score and ECE, inference time per 1,000 proteins and parameter counts. None is computed in the code or listed as a deviation.
- The pre-registration specifies Holm within the E3 family, but no E3 comparisons are made.

**Fix.** Compute these outcomes or declare each omission as a deviation. Add E3 paired deltas with Holm correction. Needs a new experiment: no.

### R04-12 (MODERATE): The PRGdb "external" set is filtered only at 90% identity with two-sided coverage, so it is not external by the paper's own 30% standard

**Location:** src/rprot/sets.py:41-56 (mmseqs `-c 0.5`, default cov-mode 0; `keep = max_id < 0.90`); manuscript L47, L77, L97.

**Evidence.**
- Of the 64 kept PRGdb proteins, 21 have no hit that passes the coverage filter. A highly identical fragment with < 50% coverage of either sequence is recorded as identity 0.
- Among the kept proteins, the median maximum identity to the benchmark is 0.36, 42 are ≥ 0.30 and 17 are ≥ 0.50.
- External sensitivity (22–61%, Table 5) therefore mixes near-homologs of training positives with unrelated cloned genes.

**Fix.**
- Filter with query coverage (cov-mode 2) and report sensitivity stratified by maximum identity to development training positives.
- Rename the set if it is not identity-controlled.

Needs a new experiment: no (reanalysis of existing release scores against stored identities).

### R04-13 (MINOR): BLAST-NN implementation is correct but under-described

**Location:** src/rprot/e2_cv.py:38-50; src/rprot/blast_prep.py:3-11; src/rprot/release.py:11-21; manuscript L51.

**Evidence.**
- I verified that self-hits are removed (e2_cv.py:44; self-hits were present for 99.99% of queries before filtering).
- Only training-fold subjects are used, and N_dev subjects are excluded (e2_cv.py:47).
- No query reached `max_target_seqs` 500, so truncation is not an issue.
- E-values in CV are computed against the whole development database, but in the release run against the training-only database, so the e-value-10 cut differs between the two.
- A query with no hits, or with equal best hits to both classes, scores 0, which creates ties.

**Fix.** Describe the precomputed all-vs-all, the self-hit removal and the tie handling in Methods. Needs a new experiment: no.

### R04-14 (MINOR): DPC-CNN early stopping uses a random, not cluster-aware, validation split

**Location:** src/rprot/models.py:46 and :56-60.

**Evidence.** No test-fold data are used; I verified this. Under cluster30, however, the 10% validation split shares homologs with the training part, so early stopping is optimistic. The best epoch is not recorded.

**Fix.** Use a grouped validation split and save the best epoch and the validation-loss curve. Needs a new experiment: yes (with R04-5).

### R04-15 (MINOR): Numbers and definitions are inconsistent between text and code

**Location:** manuscript L15 vs L77 and L101; L81 vs L97; L47; L31; L51 vs features.py:49.

**Evidence.**
- 67/68 is reported as "98.5%" (L15) and as "99%" (L77, L101).
- "29 non-NLR immune receptors" (L85, E2) and "28 immune" (L55, E3) differ because the E2 set includes a RefPlantNLR TIR-only protein. The difference is not explained.
- "Every learned method ≥ 0.938" (L97): the 0.938 is the length-only model, which L81 excludes from "learning methods".
- L47 says N_dev are "scored only when their cluster was in the test fold"; under the random protocol it is the protein, not its cluster.
- "2 accesses" (L31) are two log rows written by one release run (release.py:34 and prgminer_eval.py:32).
- ESM windows are averaged weighted by length (features.py:49), not with a plain mean.

**Fix.** Harmonise these statements. Needs a new experiment: no.

### R04-16 (MINOR): Aggregation code is fragile

**Location:** scripts/compute_statistics.py:180 and :187-188.

**Evidence.** Matched AUROCs are aligned to metric rows through two independent `glob()` calls, which relies on identical ordering. The pattern `E2/*/*/*/seed_*` would silently mix runs from stale configuration hashes if tuning changed. Each method and protocol currently has a single hash directory, so the present numbers are unaffected.

**Fix.** Compute both values in one loop and restrict to the current configuration hash. Needs a new experiment: no.

## Code–paper contradictions (file:line)

1. Methods L51 "same budget of eight hyperparameter configurations" vs src/rprot/models.py:28-29 (length_lr and dpccnn have 1 configuration) and e2_cv.py:61 (BLAST and Pfam untuned).
2. Methods L67(ii) "affects all methods equally" vs e2_cv.py:59-69 and e3.py:22-32 (only tuned methods benefit from selecting on the evaluation rows; E3 grid spread 0.28–0.57).
3. Methods L51 "re-implementation of the PRGminer architecture read from its released model graph" vs models.py:40-41 (no BatchNorm or MaxPool; Dropout added) and features.py:4 and :10-18 (alphabetical order, overlapping counts) vs external/PRGminer/PRGminer/utils.py:44 and :112-113 and the TFLite ops (BatchNorm after both convolutions).
4. Methods L67(iv) "50.6 million parameters" vs `DPCCNN._net()` = 50,727,042 parameters (models.py:40-41).
5. Methods L39 "one negative per positive" vs sets.py:38 (251/308 in development, 75/93 locked); sets.py:29 comment "within the same partition" vs sets.py:32 (edges from all positives).
6. Methods L71 "A single command (run_all.py) reproduces every result, table and figure; a quick mode exercises every code path" vs run_all.py:17-22 (no E3, statistics, tables or figures) and quick.py:12 (no BLAST, ESM-35M, E3 or release).
7. Methods L47 "locked test set … drawn at random (seed 20261129)" vs no generating code in the repository (only the reader at sets.py:27).
8. LEAKAGE_AUDIT.md / leakage_audit.py:12 cite results/audit/cross_partition_identity.json, which does not exist and which no code writes.
9. Methods L55 and Results L85 "share an architecture" vs compute_statistics.py:185 and e3.py:10 (sub-architecture composition differs; TIR-only included).
10. Methods L61 "mean and standard deviation over ten seeds" for every predictor vs DPC-CNN with 1 seed (models.py:29, Table 3). This is disclosed in L67(iv), but Table 3's caption still says "over ten seeds".
11. PREREGISTRATION secondary metrics (MCC, Brier/ECE, sensitivity, specificity, timing) vs e2_cv.py:52-57 (not computed, not declared).
12. PREREGISTRATION RQ4 criterion vs manuscript L89 (criterion met, reported as descriptive and negative).
13. Methods L47 "scored only when their cluster was in the test fold" vs e2_cv.py:25 (random protocol: per protein).
14. Methods L51 "sequences … embedded in windows and averaged" vs features.py:49 (length-weighted mean).

## Items checked and found correct

- PRGminer evaluation (prgminer_eval.py): its own DPC, Phase I index 0 = "Rgene", threshold 0.5, commit pinned.
- No locked or external rows in any development path: `dev_data()` filters on `~locked`, and blast_prep uses development rows only.
- N_dev is never in a training set (e2_cv.py:87), nor in tuning (e2_cv.py:62).
- Release models are refit on development P + N_gen only, with cluster30 configurations.
- The 95%-specificity threshold for external sensitivity is taken on locked N_gen. I verified that BLAST's threshold of 0.0 is not inflated by no-hit ties (1/64 PRGdb proteins score 0).
- Group and fold logic: `StratifiedGroupKFold` on clu30 with 3-class stratification, so no clu30 cluster is split.
- Scalers sit inside the pipelines.
- ESM masking of BOS/EOS and padding is correct (features.py:43).
- The Holm procedure is correct (stats.py:30-35), and the bootstrap paired deltas use the same resamples for every method.

## Real-reviewer checklist (REVIEW/real_reviewer_patterns.md, Section 2)

| # | Pattern | Status |
|---|---|---|
| 1 | Incremental novelty | Partly: a re-evaluation; the framing is strong but rests on fragile E2/E3 numbers (R04-1, R04-3) |
| 2 | Missing prior work | Not my remit; adequate citations of leakage literature |
| 3 | Practical utility | Addressed (receptor-inventory advice) |
| 4 | Benchmark needs guidelines | Addressed (three checks, L113) |
| 5 | Ground-truth quality | Partly; GO-based N_dev labels are a limitation (acknowledged) |
| 6 | Negatives too easy or undocumented | Addressed by design, but N_gen_len is incomplete (R04-10) and N_dev is not sub-architecture matched (R04-3) |
| 7 | Taxonomic bias | Acknowledged (L111) |
| 8 | Class balance vs prevalence | Addressed for E4; E2 AUPRC only vs N_gen |
| 9 | Curation documented | Mostly; the locked split cannot be reproduced (R04-8) |
| 10 | Homology leakage | Addressed with clu30, but cross-cluster identity is not < 30% (R04-9) |
| 11 | Stratify by closest training identity | Missing (R04-9, R04-12) |
| 12 | Model selection on test data | Problem: non-nested tuning; E3 selected on evaluation rows (R04-4) |
| 13 | Pretraining overlap | Acknowledged (ESM2, PRGminer training data) |
| 14 | Non-sequence leakage | N/A |
| 15 | Simple baselines | Present (BLAST, Pfam, length); a sub-architecture baseline is missing for E3 (R04-3) |
| 16 | SOTA competitors | Only PRGminer released; others re-implemented |
| 17 | Unequal tuning budgets | Problem (R04-4) |
| 18 | Competitor misconfigured | Problem for the retrained DPC-CNN (R04-5); released PRGminer correct |
| 19 | Ablations | Partly (length and architecture controls); no sub-architecture ablation |
| 20 | Significance and variance | Problem: seed-level tests with floor p-values; cluster count not reported (R04-2) |
| 21 | Metrics incomplete | Problem: pre-registered MCC, calibration and specificity missing (R04-11); pooled-vs-per-fold AUROC (R04-1) |
| 22 | UMAP claims | N/A |
| 23 | Underpowered | Problem: N_dev 9 clusters; E3 15 clusters; locked E3 5 clusters (R04-2, R04-6) |
| 24 | External benchmark | Present but weakly filtered (R04-12) |
| 25 | Wet-lab validation | Absent; acceptable for a benchmark |
| 26 | OOD performance | Partly (clu30) |
| 27 | Deployment conditions | Addressed (Arabidopsis proteome) |
| 28 | Error analysis | Missing per-cluster and per-sub-architecture error analysis (R04-3) |
| 29 | Circularity | Acknowledged for Pfam rule vs N_gen |
| 30 | Calibration and uncertainty | Missing (R04-11) |
| 31 | Code and data availability | Mostly; run_all is incomplete (R04-7) |
| 32 | Under-specified methods | Partly: grids, BLAST details and DPC-CNN differences not reported (R04-4, R04-5, R04-13) |
| 33 | Usability | N/A |
| 34 | Overclaiming | Problem: "no method better than chance", "not separable", "lost … once close homologs were removed" (R04-1, R04-3, R04-6) |
| 35 | Clarity and consistency | Minor inconsistencies (R04-15) |

## Scores (1–10)

- Novelty: 5
- Rigour: 4
- Statistics: 3
- Reproducibility: 5
- Clarity: 6
- Journal fit: 7

## Recommendation

**Major revision.** This is a close call with rejection. E1, the released-PRGminer result, stands. The E2 protocol effect, the "below chance" matched result and the E3 "not separable" conclusion must be re-established with:
- aggregation-robust AUROC (calibrated pooling or per-fold, both reported);
- cluster-level uncertainty;
- sub-architecture-matched contrasts with a sub-architecture baseline;
- nested tuning, at least for E3.

If the conclusions survive these analyses, the paper is a useful negative benchmark. If they do not, the title claim is not supported.
