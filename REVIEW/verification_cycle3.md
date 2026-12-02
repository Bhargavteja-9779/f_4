# Verification of open and partially addressed issues (cycle 3, independent verifier)

## Scope

This cycle covers all 52 issues in `REVIEW/issues.csv` whose status is `open` (18) or `partially_addressed` (34). Each issue was judged only against the current artefacts:

- `manuscript/manuscript.md` and `manuscript_src.md`. I re-rendered the template into a scratch file and the output was byte-identical to `manuscript.md`. `scripts/check_numbers.py` reports PASS and `scripts/verify_state.py` reports OK.
- `results/statistics_v2.json`, `results/secondary_v2.json` and `results/audit/*.json`.
- `results/runs_v2/`, `tables/`, `figures/` (images inspected) and `supplementary/`.
- `experiments/PREREGISTRATION.md` (A1–A8 and the date note), `data/DATASETS.md` and `data/LEAKAGE_AUDIT.md`.
- `src/rprot/`, `scripts/`, `run_all.py`, `requirements.txt` and `literature/` (used to check citation claims).

Response letters, `STATE/*` and `HANDOFF` were not used as evidence. To check the timestamps in the pre-registration, I converted the shallow clone into a full one with `git fetch --unshallow`. That command changes only `.git`; no tracked file was edited. The pre-registration commit is b738228 (2026-11-29 22:25 UTC). Amendments A1–A3 are 412d51d–c33006d (2026-11-30 04:48–04:55), and the first v2 result is d9bf3af (08:39).

The following are pending and were not counted against any issue:

- the random-forest E3 run (`[[MISSING E3.methods.rf_aacdpc.cluster30.obs_seed0]]`, and the rf rows in Table 4, Figure 5 and Table S5);
- the Holm family size, currently 10 and due to become 12;
- author, affiliation, funding and repository placeholders;
- the PRGdb licence.

Per-issue verdicts and evidence are in `REVIEW/verification_cycle3.csv`.

## Counts by severity × verdict

| Severity | closed | justified | partially_addressed | still_open | human_required | total |
|---|---:|---:|---:|---:|---:|---:|
| FATAL    | 1 | 0 | 1 | 0 | 0 | 2 |
| MAJOR    | 3 | 1 | 5 | 0 | 0 | 9 |
| MODERATE | 9 | 0 | 12 | 0 | 0 | 21 |
| MINOR    | 15 | 1 | 4 | 0 | 0 | 20 |
| **Total**| **28** | **2** | **22** | **0** | **0** | **52** |

Cycle 2 raised 17 new problems (V2-1 to V2-17). Thirteen are now closed. V2-1 (FATAL) is closed: the A6–A8 amendments are now disclosed as non-blind. V2-3 (MAJOR) is closed because Table 4 and Figure 5 are now current. V2-6 and V2-16 remain partially addressed.

## What remains for each FATAL / MAJOR issue that is not closed

- **R11-1 (FATAL, partially_addressed).**
  - E3 is still underpowered: the minimum detectable AUROC is 0.71–0.79.
  - BLAST loses its signal once the model is refitted without the dominant cluster.
  - The title still frames the paper as a discovery. The reviewer's alternative fix was to reposition it as a methods/guidance paper, and that was not done.
  - Part of the new E5 consequence (the AUROC of the score) is post-hoc and labelled as if it were pre-specified (V3-1). Fix this first.
  - Whether the remaining contribution is sufficient is then an editorial judgement.
- **R00-4 (MAJOR, partial).**
  - Run the released PRGminer on its published example or test set and report agreement with the paper.
  - At minimum, compare the observed 99.4% sensitivity and 95.6% generic specificity with the published figures.
- **R01-6 (MAJOR, partial).**
  - Report the Phase II class output for N_dev.
  - Name the known immune kinases among the calls (BIK1, PBS1, PBL1).
  - Run NLRtracker or NLR-Annotator, or state why not.
- **R02-1 (MAJOR, partial).**
  - DREM, R-Predictor and WheatRPred were not evaluated, and the reason given is contradicted by the repository's own search log (V3-3).
  - A DREM v1.0.0 release exists (`literature/search_log.csv:74`).
  - Either evaluate them, or give the true reason and restrict the title and Conclusion to the tools actually tested.
- **R04-3 (MAJOR, partial).**
  - Add a length-matched E3 analysis, or a length-stratified check. The length-only E3 AUROC is 0.27, so length is strongly structured within this contrast.
  - Report an LRR-RLK-only stratum.
- **V2-6 (MAJOR, partial).** State how the 16 Frontiers in Plant Science articles were selected (source, query or ranking, date) and give the scoring rubric.
- **R04-6 (MAJOR, justified).** The text states that the pre-registered locked rule was met and explains why it was replaced. Nothing further is required. Optionally, drop the 5-cluster percentile intervals from Table S2.

## NEW problems

**V3-1 — FATAL (integrity: post-hoc analyses presented as pre-specified, one of them in the Abstract)**

- **Location:**
  - `manuscript/manuscript.md:59` ("This analysis is descriptive and was specified before it was run");
  - `:95`, the surface-receptor developmental share of 28–41% and the score AUROC of 0.52–0.58;
  - `:15`, the Abstract ("its score did not separate these … (AUROC 0.52–0.58)").
- **Evidence:**
  - Amendment A7 item 2 (`experiments/PREREGISTRATION.md:106`, commit 0885523, 2026-12-01 21:37) specifies the E5 outcomes: the developmental share of calls, the architecture fractions, the no-homolog fraction and the NLR-only rule.
  - It does not specify the surface-receptor share or the AUROC of PRGminer's score for immune-nearest versus developmental-nearest calls.
  - Both were added in commit 9ef0d42 (2026-12-01 21:57). That was after the first E5 results (3d18022, 21:48), and the diff already contains per-species values. The code is `scripts/compute_statistics_v2.py`, lines added in 9ef0d42 (`surface_score_auroc_imm_vs_dev`).
- **Fix:**
  - At L59, change the wording to: "The primary and secondary E5 outcomes were specified before it was run (amendment A7); the restriction to cell-surface receptor calls and the AUROC of PRGminer's score between immune- and developmental-nearest calls were added after the first species had been analysed and are exploratory."
  - Mark the clause in the Abstract as exploratory, or drop it.

**V3-2 — FATAL (integrity: the stated resampling count and design are not what the code does, an undisclosed deviation from A1 item 3)**

- **Location:**
  - `manuscript/manuscript.md:63` ("paired cluster bootstrap (2,000 resamples …)");
  - the Table 3 caption (`:303`) and Table S7.
- **Evidence:**
  - `scripts/compute_statistics_v2.py:8` sets `B = 1000` for every E2 interval and paired difference in `E2_boot`. The p-values have denominator 1001 (for example `E2_boot.N_dev.delta_vs_svm.pfam_rule.p` = 824/1001).
  - A1 item 3 and the original pre-registration (`PREREGISTRATION.md:44`) specify 2,000.
  - The bootstrap uses the seed-0 predictions only (lines 45–47), so the AUROCs in Table S7 are seed-0 values that differ from the ten-seed means in Table 3. For example, N_dev ESM2-35M cluster30 is 0.917 in S7 against 0.913 in Table 3. Neither the text nor S7 says this.
  - By contrast, E3 does use 2,000 resamples (`src/rprot/e3v2.py:93`).
- **Fix:**
  - Either rerun with B = 2000, or correct L63 to "1,000 resamples" and declare the deviation.
  - State in L63 and in the S7 header that the intervals are computed from the seed-0 out-of-fold predictions and ignore refitting variability.

**V3-3 — FATAL (integrity: the justification for not evaluating competitors is contradicted by repository files)**

- **Location:** `manuscript/manuscript.md:51`: "the released PlantDRPpred archive, DREM and R-Predictor became available after the pre-registration and were not evaluated".
- **Evidence:**
  - `literature/search_log.csv:25` is an OpenAlex query at 2026-11-29T21:43 UTC. It returned R-Predictor ("Machine learning empowers precise discovery of disease-resistance genes in plants", 10.1093/plphys/kiag276) before the pre-registration commit b738228 (22:25 UTC).
  - The DREM preprint DOI 10.64898/2026.10.21.760626 is date-stamped 2026-10-21.
  - `search_log.csv:74` found a DREM v1.0.0 release (figshare 10.6084/m9.figshare.34759314) on 2026-11-30.
- **Fix:** Replace the sentence with the true reason, for example: "were not included in the pre-registered comparison and were identified during review; a DREM release exists but was not evaluated". Better still, evaluate DREM and the released PlantDRPpred on N_dev and N_gen_len.

**V3-4 — MODERATE (selective reporting in E3)**

- **Location:** `manuscript/manuscript.md:87`: "No learned method passed … the closest, ESM2-35M, was nominally above its null … (permutation p 0.04)".
- **Evidence:**
  - Under random CV, the CKSAAP-SVM is further above its null: seed-0 0.822 against a 95th percentile of 0.791, p 0.014, Holm 0.112 (`E3.methods.svm_cksaap.random`).
  - In the refit without the dominant cluster (S-A8), the random-CV SVM scores 0.864 with p 0.012, higher than BLAST's 0.842 with p 0.019 (`E3_dropdom.methods.svm_cksaap.random`, `…blast_nn.random`; Table S5).
  - The text reports BLAST under random CV after the refit (0.804) but says nothing about the SVM.
- **Fix:**
  - Name the SVM's random-CV results.
  - Describe them as nominal and not robust to Holm correction, and note that random CV keeps family members on both sides.
  - Change "the closest" to "under cluster-disjoint CV, the closest".

**V3-5 — MODERATE (a central claim with no identifying artefact)**

- **Location:** `manuscript/manuscript.md:15`, `:87`, `:103`, `:107` and `:117`, all of which say the signal is "confined to one receptor family".
- **Evidence:** The dominant 30%-identity cluster (48 proteins: 13 immune, 35 developmental; `E3_extra.folds_seed0[0]`) is not identified in any table, supplementary file or results key. There are no member accessions and no LRR-RLK subfamily, so the reader cannot check that it is one receptor family.
- **Fix:**
  - Add the members of the dominant cluster, with their subfamily and function, to Table S6. This also serves the error analysis asked for in R00-13.
  - Name the family in the Results.

**V3-6 — MODERATE (miscitations)**

- **Location:** `manuscript/manuscript.md:109` and `:107`.
- **Evidence:**
  - At L109, Pandey et al. 2026 (WheatRPred) is cited for "recent tools make the architecture basis explicit". The project's own `literature/matrix.csv:52` describes WheatRPred as a "CNN/BiLSTM/Transformer R-protein classifier", and REVIEW/review_R02.md:40 calls it "another 2026 predictor of the audited type".
  - At L107, Lin et al. 2023 (the ESM2 paper) is cited for "a distinction that NB-ARC detection makes without learning". That paper does not support this claim.
- **Fix:**
  - Move WheatRPred to the list of audited-type predictors in the Introduction.
  - Cite NB-ARC-based annotators (Steuernagel et al. 2020; Kourelis et al. 2021) for the NB-ARC point, or remove the citation.

**V3-7 — MINOR (inaccurate statement about the external access)**

- **Location:** `manuscript/manuscript.md:31`: "An external set was evaluated once, by a single logged access after all development runs had finished."
- **Evidence:** `results/test_access_log.csv` row 3 records the access at 2026-11-30T11:32. Several analyses followed it: the A6 E3 reruns (feb538b, 17:55), the S-A8 refits, the 40/60/90% identity runs (75ec50b), E5, and the rf E3 run that is still in progress.
- **Fix:** Replace "after all development runs had finished" with "after the main v2 development runs; later E3 reruns, sensitivity analyses and E5 did not use the external set".

**V3-8 — MINOR (number presentation)**

- **Location:** `manuscript/manuscript.md:107`, `:87`, `:83` and `:63`.
- **Evidence:**
  - L107 gives the BLAST refit as 0.62 (the ten-seed mean), while the Abstract and Results give 0.61 (seed 0).
  - L87 gives the null 95th percentiles as "0.71–0.79 across methods", but that range is for cluster-disjoint CV only. The length null under random CV is 0.655 (`E3.methods.length_lr.random.null_q95`).
  - L83 renders a degenerate range, "0.95–0.95". It also says "at 40%, 60% or 90% … instead of 30%", but the range includes the 30% value: `blast_Ndev_id_range` is computed over all `cluster*` keys (`compute_statistics_v2.py:173`), and the 0.95 upper end is the 30% value.
  - L63 cites Table S4 for all secondary outcomes, but S4 holds only sens/spec/MCC/Brier/ECE. The identity-sensitivity AUROCs, the Newcombe intervals and the implied precision are not tabulated.
- **Fix:**
  - Use the seed-0 value 0.61 at L107.
  - Qualify the L87 range as "under cluster-disjoint CV".
  - Compute the identity range over the 40/60/90% keys only and write "≈0.95" for length.
  - Add the identity-sensitivity, Newcombe and implied-precision values to S4.

**V3-9 — MINOR (out-of-date reproducibility documents)**

- **Location and evidence:**
  - `data/DATASETS.md:6` says RefPlantNLR has "415 NLRs (347 after duplicate removal)"; that is v1, and v2 has 407.
  - `data/DATASETS.md:4` says "P_imm_exp 101"; that is the count before deduplication, and the benchmark has 64.
  - `data/LEAKAGE_AUDIT.md:5` says N_dev and D_dual are "scored only when their 30%-identity cluster is a test fold". That is wrong for random CV and is the error already fixed in the manuscript under V2-13.
- **Fix:** Regenerate both documents from the v2 counts and correct the wording for random CV.
