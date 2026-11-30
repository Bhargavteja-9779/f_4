# Review R03 (round 3): statistical review

Reviewer profile: statistician. Scope: units of analysis, seeds, cluster-bootstrap intervals (src/rprot/stats.py, scripts/compute_statistics.py), test choice and assumptions, multiplicity, effect sizes, power, p-hacking signs, and every deviation from experiments/PREREGISTRATION.md. I recomputed a sample of manuscript numbers from results/statistics.json and the raw prediction files. My scratch code is in the session scratchpad (e3null.py). I ran no model on locked-test or external rows. For the locked set I only summarised the existing prediction files in results/release/.

## Summary of the submission

The manuscript argues that plant R-protein predictors detect receptor architecture and length, not immune function. The evidence has three parts:
- E1: the released PRGminer model calls 67 of 68 developmental receptors R.
- E2: retrained models are run under random and 30%-identity cluster-disjoint CV against three negative tiers, plus a post-hoc architecture-matched decomposition.
- E3: immune and developmental non-NLR receptors are contrasted directly (28 vs 57 proteins in 15 clusters; locked subset 6 vs 11 in 5 clusters).

## Overall assessment

The E1 result is robust. I recomputed it: Wilson 92.1–99.7% for 67/68, and Fisher p = 7.3e-88. It also holds at the cluster level: 12 of the 13 N_dev clusters are called 100% R, and the single uncalled protein is a singleton. The proteome numbers also reproduce exactly from results/release/E4_arabidopsis.csv.gz (1,855 calls; 705/729 receptors; 62.0% of calls non-receptor; 4.09% of non-receptor proteins called).

The paper's second claim is much stronger: "no method was better than chance", "immune receptors were not separable by any method", "do not identify immune function". This claim rests on analyses with very little statistical information:
- The developmental tier has 57 development proteins in 9 clusters, and one cluster holds 30 of the 68 proteins.
- E3 has 15 clusters, three of which hold 62 of the 85 proteins and contain both classes.
- The locked E3 subset has 5 clusters.

Uncertainty is shown as standard deviations over ten seeds that share the same data and nearly the same folds, which understates it badly. The protocol test is a Wilcoxon test over these seeds; it is pseudo-replicated and its p-value sits at its floor. The one pre-registered decision rule for RQ4 was arguably met on the locked test. The manuscript calls this result "descriptive, as pre-registered" and does not list the change. Several pre-registered analyses are not reported. None of this overturns E1, but the negative conclusions about E2 and E3 have to be rewritten as "inconclusive at this sample size", with calibrated nulls and minimum detectable effects.

## Numbers I verified (all match unless noted)

| Claim (location) | Source | My recomputation |
|---|---|---|
| 67/68 N_dev called, 95% CI 92.1–99.7% (Abstract, Results) | E1 dev+locked predictions | 0.9213–0.9974; matches. The Abstract says 98.5% and the Results say 99%: inconsistent rounding |
| Fisher p < 0.001 | statistics.json E1_all | 7.29e-88 (protein-level; see R03-9) |
| 399/401 positives, 98.2–99.9% | E1 | matches |
| PRGdb 38/64 (59%) | predictions_prgdb.csv.gz | matches |
| E4: 1,855 calls; 705/729; 62% non-receptor; 4.1% | E4_arabidopsis.csv.gz | matches |
| SVM N_dev 0.665 random to 0.520 cluster30 | raw E2 predictions, 10 seeds | 0.665 ± 0.012; 0.520 ± 0.023; matches |
| ESM2-35M N_dev cluster30 0.938 | raw | matches |
| Matched SVM 0.347, ESM2-35M 0.532 | raw | matches |
| SVM N_dev cluster30 pooled CI | own cluster bootstrap | 0.519 (0.298–0.970), compared with statistics.json 0.294–0.972; matches |
| E3 pooled AUROCs (0.672, 0.666, 0.664, 0.505, 0.493, 0.324) | raw E3 predictions | all match |
| Holm-adjusted Wilcoxon p = 0.012 | statistics.json | 0.01171875 = 6 × 2/1024, the smallest value the test can produce (R03-3) |

The numbers match. My concerns are with what they are used to conclude.

## Issues

### R03-1 (MAJOR): the pre-registered RQ4 decision rule was arguably met on the locked test, and the manuscript does not say so

- **Location:** Results "Immune and developmental receptors…", last paragraph; Methods "Deviations"; Abstract; PREREGISTRATION.md, "Pre-specified outcomes" (RQ4) and the 2026-11-30 release deviation; supplementary/tableS3_e3_locked.csv.
- **Evidence:**
  - The pre-registration states that "discrimination exists" only if "the 95% cluster-bootstrap CI of the best model's AUROC excludes 0.5 on the locked test". On the locked test, ESM2-35M scored 0.909 (0.676–1.000) and BLAST 0.803 (0.712–0.955); both intervals exclude 0.5.
  - The release deviation (commit fc3e4f0, before any E3 result, which is acceptable) relabelled the locked E3 result "descriptive". The manuscript nevertheless writes "We read these locked-test values as descriptive, as pre-registered".
  - The Deviations section (items i–v) does not list the change of the RQ4 decision rule. "Best model" is also never defined. If it means best on development data, that is length (locked 0.545, 0.079–1.000) and the rule fails. If it means best on the locked test, the rule passes.
  - The Abstract reports only the development E3 value (0.67) and omits locked values that point the other way.
- **Why it matters:** this is selective reporting of a pre-registered outcome, and the text misstates what the pre-registration says. In fact the locked E3 test cannot support either direction:
  - 4 of the 6 locked immune receptors sit in one all-immune cluster.
  - 6 of the 11 developmental receptors sit in one all-developmental cluster (cluster composition [0/1, 2/5, 0/1, 0/6, 4/4]).
  - So the locked AUROC is largely a contrast between two protein families.
  - A percentile bootstrap over 5 clusters has very few distinct resamples and gives degenerate upper bounds of 1.000.
- **Fix:**
  - State the original RQ4 rule and add the change to the Deviations list with its date.
  - Define "best model" and report the outcome of the rule.
  - Say explicitly that, by the original rule, ESM2-35M and BLAST met it.
  - Explain why that outcome is not interpretable: 5 clusters, and the classes are confounded with cluster.
  - Mention the locked E3 values in the Abstract or drop the E3-based claim from it.
- **Needs experiment:** no.

### R03-2 (MAJOR): E3 has little power and its pooled AUROCs are not calibrated against a null; development values of 0.32–0.67 fall within what a structured null produces

- **Location:** Results E3; Table 4; Figure 5; Abstract ("best pooled AUROC was 0.67"); Discussion; src/rprot/e3.py.
- **Evidence:**
  1. **Cluster structure.** The 15 clusters have members (immune/total) 5/35, 8/19, 5/8 and so on. The three largest clusters hold 62 of 85 proteins, and all three contain both classes.
  2. **The seeds are not replicates.** StratifiedGroupKFold puts the 35- and 19-member clusters in their own folds for every seed, and the 10 seeds give only 9 distinct partitions. Fold composition is almost identical: seed 0 (pos, n) = (5,14), (8,19), (5,9), (5,8), (5,35); seed 1 = (5,12), (8,19), (5,8), (5,11), (5,35). Seed SDs of 0.005–0.046 therefore measure nothing.
  3. **Pooled and per-fold AUROCs disagree.**
     - Length: 0.672 pooled, 0.569 mean per fold.
     - Random forest: 0.335 pooled, 0.455 per fold.
     - So between-fold shifts in score scale drive the pooled value.
  4. **Inner tuning shows the same artefact.** In the inner tuning (tuning.json), 7 of 8 ESM2-8M configurations, all 8 random-forest configurations and all 8 SVM configurations score below 0.5. A model trained on the contrast and scoring 0.28–0.47 in the same CV points to a systematic below-chance artefact of grouped CV with mixed-class clusters of unequal size, not to "anti-signal".
  5. **My null simulation** used the actual E3 clusters and folds, balanced LR, and 300 replicates.
     - A pure-noise feature gives pooled AUROC with mean 0.485 and 95% range 0.34–0.62.
     - A feature that is shared within clusters (a homology-like nuisance) gives mean 0.483 and 95% range 0.25–0.70.
     - Under that null, P(AUROC ≥ 0.666) ≈ 0.10 and P(AUROC ≤ 0.324) ≈ 0.22.
     - The observed ESM2-35M, BLAST, length and random-forest values are all compatible with that null.
     - A protein-level label permutation for the length model gives p ≈ 0.02, which is anti-conservative because it ignores clusters.
  6. **Power.** Even ignoring clustering, the Hanley–McNeil SE of the AUROC at 0.5 with 28 vs 57 proteins is about 0.067, so the minimum detectable AUROC at 80% power is about 0.69. With 15 clusters and a design effect from 35- and 19-member clusters, it is well above 0.75.
- **Why it matters:**
  - The manuscript draws two readings from E3: "weak separation … of a size that protein length alone also reaches", and BLAST's interval "excluded 0.5".
  - Neither is supported. The data cannot distinguish AUROC 0.5 from about 0.75, and the cluster-bootstrap CIs are conditional on fixed out-of-fold scores. Those CIs ignore refitting and fold variability, so the BLAST interval of 0.566–0.836 is not a valid test against chance.
  - "Not separable with current data" is acceptable only if framed as "underpowered and inconclusive".
- **Fix:**
  - Calibrate E3 against a cluster-respecting null: permute labels with the whole pipeline refitted, ideally permuting within clusters or at cluster level, at least 200 permutations. This is cheap for LR, SVM, RF and BLAST.
  - Report per-fold or leave-one-cluster-out AUROCs alongside pooled ones.
  - Report a minimum detectable effect.
  - Drop seed SDs for E3, or explain that seeds change almost nothing.
  - Rewrite the E3 conclusions and the Abstract as inconclusive at this sample size.
- **Needs experiment:** yes (cheap permutation refits).

### R03-3 (MAJOR): seed SDs and Wilcoxon tests over seeds are pseudo-replication; the uncertainty shown in Figure 3 and Table 3 is too small by more than an order of magnitude

- **Location:** Table 3; Figure 3 (error bars are SDs); Results "Generic negatives…" ("Wilcoxon over seeds, Holm-adjusted p 0.012"); Methods "Metrics and statistics"; scripts/compute_statistics.py (protocol-effect block).
- **Evidence:**
  - The ten seeds reuse the same proteins and differ only in fold assignment. For length, Pfam and ESM the SDs are 0.000–0.003.
  - A two-sided exact Wilcoxon test with n = 10 can never go below 2/1024 = 0.00195. With Holm over 6 methods the floor is 0.0117, and that is exactly the value reported for the SVM, BLAST and random forest. The p-value therefore only says that all 10 differences had the same sign. It carries no information about magnitude or about generalisation to new proteins.
  - Meanwhile the cluster-bootstrap intervals in statistics.json are very wide. N_dev cluster30: SVM 0.519 (0.294–0.972), BLAST 0.838 (0.638–0.992), DPC-CNN 0.703 (0.560–0.924). The N_dev tier has 9 development clusters, and one of them holds 30 proteins.
  - Table 3 shows SVM 0.520 ± 0.023 with no interval.
- **Why it matters:** a reader sees tight error bars and a "significant" protocol effect. The real inferential unit (the cluster) gives intervals 10–30 times wider. The claimed protocol effects may be right: my paired cluster bootstrap of Δ(random − cluster30) for the SVM on N_dev gives 0.149 (95% CI 0.010–0.251), so that one survives, barely. But the reported test is not a valid inference for any of them.
- **Fix:**
  - Replace the Wilcoxon-over-seeds test with a paired cluster bootstrap of ΔAUROC between protocols on the same proteins (the stats.py machinery already does this for methods).
  - Report Δ with a 95% CI for each method, with Holm across methods.
  - Show cluster-bootstrap CIs, not seed SDs, as error bars in Figure 3 and Table 3, and keep the seed SD as a secondary column.
  - State the effective number of N_dev clusters in the Methods.
- **Needs experiment:** no.

### R03-4 (MAJOR): the headline negative claim rests on a post-hoc analysis whose intervals, computed but not reported, include clearly useful discrimination

- **Location:** Title; Abstract ("no method was better than chance (AUROC 0.28–0.53)"); Results (Figure 3D paragraph); Discussion paragraphs 1 and 4; Conclusion; statistics.json E2_dev_bootstrap["matched|cluster30"].
- **Evidence:**
  - The architecture-matched decomposition is post hoc. It was recorded in commit 650c776 after the E2 results, and it is honestly labelled exploratory in Methods, but not in the Abstract, Title or Conclusion.
  - Its cluster-bootstrap CIs are in statistics.json but appear nowhere in the manuscript:
    - BLAST 0.499 (0.354–0.888)
    - ESM2-35M 0.534 (0.349–0.733)
    - ESM2-8M 0.503 (0.327–0.690)
    - random forest 0.328 (0.220–0.630)
    - length 0.284 (0.123–0.540)
  - None excludes 0.5 in either direction, so "values below 0.5 mean that developmental receptors received higher R scores" is also not established.
  - The "same architecture" positives include 3 TIR-only proteins (2 P_imm_exp and 1 RefPlantNLR), although N_dev contains no TIR-only proteins. This is why the matched analysis has 29 positives and E3 has 28.
  - The paired Holm-corrected comparisons between methods within this tier are all non-significant (smallest p_holm = 0.196), and none is reported.
- **Why it matters:** "not better than chance" is an absence-of-evidence claim. With upper limits of 0.73–0.89, the data are compatible with useful separation. The Title and Abstract present an exploratory, underpowered null as a demonstrated negative.
- **Fix:**
  - Report the CIs in the text and in Figure 3D.
  - Label the analysis exploratory in the Abstract.
  - Phrase the result as "we found no evidence of separation; the data cannot exclude AUROCs up to about 0.7–0.9".
  - Either drop the TIR-only proteins or state that they are included.
  - Soften the Title and Conclusion so that they rest on E1 (which is robust) rather than on E2-matched and E3.
- **Needs experiment:** no.

### R03-5 (MODERATE): several pre-registered analyses are missing without disclosure

- **Location:** PREREGISTRATION.md (Splits; Metrics; Statistical tests; RQ5); Methods "Metrics and statistics"; Table 3.
- **Evidence:** the following were pre-registered but are not reported, and the Deviations section does not mention them:
  1. Sensitivity analysis at 40, 60 and 90% identity (clu40/60/90 exist in the data).
  2. MCC, sensitivity and specificity at threshold 0.5, Brier score and ECE, inference time and parameter counts.
  3. A Newcombe CI for the FPR difference between N_dev and N_gen.
  4. ΔAUROC with CI for method comparisons. These are computed (delta_vs_svm_cksaap with Holm) but never reported. Several of them undercut the narrative: on N_dev cluster30, ESM2-35M vs SVM has Δ = 0.42 but p_holm = 0.196.
  5. A Holm family for E3. No E3 test is computed at all.
  6. RQ5: "implied precision under plausible prevalence".
  - The Methods also say AUPRC is reported, but Table 3 has no AUPRC column.
- **Why it matters:** omitting pre-registered outcomes without explanation is a recognised form of selective reporting, and it weakens the paper's main selling point, which is pre-registration.
- **Fix:**
  - Report every pre-registered quantity, in supplementary tables if necessary.
  - Explicitly list any analysis that was dropped, with the reason.
  - Add AUPRC to Table 3 or remove the claim from the Methods.
- **Needs experiment:** yes for the 40/60/90% identity reruns; the rest is re-analysis.

### R03-6 (MODERATE): "The release run reproduced the development conclusions" cannot be tested, and the point estimates do not reproduce

- **Location:** Results "Locked test set and external set"; Table 5.
- **Evidence:**
  - Table 5 gives no intervals, although the pre-registration requires cluster-bootstrap CIs. The locked N_dev tier is 11 proteins in 4 clusters, and the locked positives come from 10 clusters.
  - From the existing locked prediction files (no new model run), my locked N_dev cluster-bootstrap CIs are:
    - SVM 0.726 (0.123–1.000)
    - length 0.838 (0.309–0.995)
    - DPC-CNN 0.753 (0.346–0.976)
    - ESM2-35M 0.909 (0.614–1.000)
  - The SVM locked N_dev value (0.726) is well above its development cluster30 value (0.520), and length is 0.838 against 0.699. The architecture-matched contrast was not evaluated on the locked set at all.
- **Fix:**
  - Add cluster-bootstrap CIs to Table 5.
  - Replace "reproduced" with a statement that the locked set is too small to confirm or refute the development N_dev estimates.
  - If the authors pre-specify it now, report the matched contrast on the locked set from the existing predictions, labelled post hoc.
- **Needs experiment:** no.

### R03-7 (MODERATE): hyperparameters were selected on the evaluation rows, and the claim that this "affects all methods equally" is unsupported

- **Location:** Methods "Predictors" and Deviation (ii); src/rprot/e2_cv.py tune(); src/rprot/e3.py.
- **Evidence:**
  - tune() runs 3-fold CV over all training-eligible development rows, and the chosen configuration is then evaluated by outer CV on the same rows. In E3, the 8-configuration selection is made on the same 85 proteins that produce the reported AUROC.
  - The selection optimism therefore falls only on the tuned methods (SVM, RF, ESM). Length, BLAST and the Pfam rule have no grid, so the effect is not equal across methods.
  - In E3, ESM2-35M's selected C = 1 had an inner AUROC of 0.565, against 0.346 for C = 0.001. That spread is a large selection effect relative to the reported 0.666.
  - The deviation itself is disclosed and dated before the learned runs, which is acceptable as process.
- **Fix:**
  - Run nested tuning at least for E3 and for the cluster30 N_dev comparison; this is cheap for LR, SVM and RF.
  - Alternatively, quantify the optimism, for example by reporting the AUROC of every grid point.
  - Delete "affects all methods equally".
- **Needs experiment:** yes (cheap).

### R03-8 (MODERATE): H2 is confounded, H3 is satisfied by construction, and the Discussion overstates the protocol effect

- **Location:** Methods (decision rules); Results ("supporting H2", "supporting H3"); Discussion paragraph 1 ("Retrained composition models lost most of their apparent ability to reject developmental receptors once close homologs were removed").
- **Evidence:**
  - H2 compares N_gen under random splits with N_dev under cluster splits, so it changes the tier and the protocol at once. Any model that detects architecture passes it whatever the homology effect.
  - The homology-specific estimate is the within-tier protocol effect, and it is −0.145 (SVM), −0.066 (RF), −0.091 (BLAST) and 0.000 (both ESM models). For RF (0.913 to 0.846) this is not "most of their apparent ability".
  - H3 is met trivially by the Pfam rule (AUROC 1 by construction). The BLAST part of H3 is informative: 0.995 against the best composition model's 0.997, with paired Δ p_holm = 0.999.
- **Fix:**
  - Report the within-tier protocol Δ (with cluster CIs, see R03-3) as the evidence for homology inflation.
  - State that H2 as pre-registered cannot separate architecture from homology.
  - Rest the H3 support on BLAST only.
  - Reword the Discussion sentence (the claim holds for the SVM only).
- **Needs experiment:** no.

### R03-9 (MINOR): the E1 tests and intervals treat proteins as independent

- **Location:** Results E1; Table 2; Figure 2.
- **Evidence:** N_dev has 68 proteins in 13 clusters, one of which holds 30. The Wilson CI and the Fisher p (7e-88) assume 68 independent proteins. At the cluster level, 12 of 13 N_dev clusters are fully called R (Wilson 66.7–98.6%).
- **Fix:** add the cluster-level summary, or a cluster-bootstrap CI, next to the protein-level one. The conclusion is unaffected.
- **Needs experiment:** no.

### R03-10 (MINOR): the length-matched tier is smaller than pre-registered, and this is not disclosed

- **Location:** Methods "Negative tiers"; src/rprot/sets.py; Table 2.
- **Evidence:** the pre-registration says "size = number of positives" (401). The tier actually has 326 proteins (251 development, 75 locked), because some length deciles lacked enough generic proteins. The long-protein deciles are therefore under-represented.
- **Fix:** disclose this as a deviation, give the per-decile shortfall, and report the length distribution of the matched set.
- **Needs experiment:** no.

### R03-11 (MINOR): deviation dates do not match the git timestamps that are said to prove them, and the pre-registered E3 sample sizes are wrong

- **Location:** PREREGISTRATION.md Deviations; Methods "Deviations".
- **Evidence:**
  - The deviations dated "2026-11-30" (tuning, release protocol, post-hoc decomposition) were committed on 2026-11-29 between 22:32 and 23:16 UTC (commits 1bbb0c8, fc3e4f0, 650c776). The order relative to the results is supported by git, so I see no sign of retrospective change. The labels are nevertheless wrong.
  - The pre-registration says RQ4 has "32 immune vs 68 developmental receptors in development data", but the actual numbers are 28 and 57 (68 is the full N_dev set).
- **Fix:** correct the dates, or state the time zone; correct the pre-registered n in a dated note.
- **Needs experiment:** no.

### R03-12 (MINOR): internal inconsistencies

- **Location:** Abstract, Results, Discussion.
- **Evidence:**
  - 67/68 is given as "98.5%" in the Abstract and as "99%" in the Results and Discussion.
  - Positives in the matched analysis are given as 29 in E2 and as 28 in E3 without explanation.
  - "Every learning method other than the length-only model reached ≥ 0.984" (development) sits next to "at least 0.938 for every learned method" (release), where the 0.938 is the length model.
- **Fix:** use consistent rounding and definitions.
- **Needs experiment:** no.

### R03-13 (MINOR): bootstrap implementation details

- **Location:** src/rprot/stats.py; statistics.json.
- **Evidence:**
  - Paired bootstrap p-values are stored as 0.0; they should be reported as < 1/B.
  - Resamples containing a single class are silently dropped, which conditions the interval. Report how many were dropped; with 5 clusters this is substantial.
  - The CIs are computed on seed-averaged out-of-fold scores, so they ignore refitting variability. State this.
  - For the 5-cluster locked E3 set, percentile intervals are not meaningful and should not be presented as intervals.
- **Fix:** document these choices; report p < 0.0005; report the number of discarded resamples.
- **Needs experiment:** no.

### R03-14 (MINOR): DPC-CNN results are single-seed but enter pooled claims

- **Location:** Abstract (≥ 0.98), the H2 statement, Figure 3 (DPC-CNN*).
- **Evidence:** DPC-CNN is one of the pre-registered "composition models 2–4" for H2, and it sets the minimum of 0.984. It has one seed and no CI is shown.
- **Fix:** show its cluster-bootstrap CI (already computed: N_gen cluster30 0.984, 0.967–0.993), and note that it is single-seed wherever it enters a pooled claim.
- **Needs experiment:** no.

## Checklist against REVIEW/real_reviewer_patterns.md, Section 2 (statistics-relevant items in detail)

- **#10 and #11, homology leakage and stratification by identity.** The 30% cluster-disjoint protocol is good. The pre-registered 40/60/90% sensitivity analysis is missing (R03-5), and there is no closest-training-identity breakdown.
- **#12, model selection on evaluation data.** Present (R03-7).
- **#13, overlap with pretraining data.** ESM2 and PRGminer overlap is disclosed in the limitations; acceptable.
- **#15 to #17, baselines and like-for-like comparisons.** BLAST, the Pfam rule and length baselines are a strength. Tuning budgets are equal in number but not in effect (R03-7).
- **#20, uncertainty.** Error bars exist but use the wrong unit (R03-3).
- **#21, metrics.** Pre-registered MCC, calibration and AUPRC are missing (R03-5).
- **#23, underpowered analyses.** The central problem (R03-2, R03-4, R03-6).
- **#24, external validation.** PRGdb sensitivity is given without an interval in the text; the Table 2 Wilson interval is fine.
- **#29, circularity.** The Pfam rule against N_gen is acknowledged; H3 should not count it as support (R03-8).
- **#34, overclaiming.** The Title, Abstract and Conclusion turn non-significant, underpowered results into demonstrated negatives (R03-1, R03-4).
- **#35, clarity and consistency.** See R03-12.
- **Items #1–9, #14, #18–19, #22, #25–28, #30–33.** These are outside my statistical remit. I saw nothing statistically relevant beyond the points above. #22 (UMAP claims) does not apply.

## Signs of p-hacking

I found no evidence of result-driven changes before results:
- The test lock is clean: no development E1 prediction ID is in the locked set, and the access log has one release run.
- The deviations precede the results they affect, according to git.
- The one post-hoc analysis is declared.

The concern is selective emphasis rather than p-hacking:
- the locked E3 values that met the original RQ4 rule;
- the unreported paired method comparisons;
- the unreported matched-analysis CIs;
- the unreported identity-threshold sensitivity analysis.

Each of these would weaken the clean "architecture, not function" narrative, and none of them appears in the manuscript.

## Scores (1–10)

- Novelty: 6
- Rigour: 4
- Statistics: 3
- Reproducibility: 8 (every number I checked reproduced from the files)
- Clarity: 6
- Journal fit: 7

## Recommendation

**Major revision.**
- **Stands:** E1, the PRGminer false-positive result, is solid and publishable.
- **Must change:**
  - Recalibrate the E2-matched and E3 analyses against a cluster-respecting null.
  - Report uncertainty at the cluster level throughout.
  - Report every pre-registered outcome, including the original RQ4 rule.
  - Reframe the immune-versus-developmental conclusions as inconclusive given about 9–15 independent clusters.
