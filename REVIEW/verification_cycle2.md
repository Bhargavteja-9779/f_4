# Verification of open and partially addressed issues (cycle 2, independent verifier)

Scope: all 72 issues in `REVIEW/issues.csv` with status `open` or `partially_addressed`. Each was judged against the current files: `manuscript/manuscript.md` and `manuscript_src.md`, `results/statistics_v2.json`, `tables/`, `figures/`, `supplementary/`, `experiments/PREREGISTRATION.md` (A1–A8), `data/DATASETS.md`, `data/LEAKAGE_AUDIT.md`, `src/rprot/`, `scripts/` and `run_all.py`. The response letters were not taken as evidence. The verdict for each issue is in `REVIEW/verification_cycle2.csv`. The missing random-forest E3 placeholder was not counted against any issue.

## Counts by severity × verdict

| Severity | closed | justified | partially_addressed | still_open | human_required | total |
|---|---:|---:|---:|---:|---:|---:|
| FATAL    | 1 | 0 | 1 | 0 | 1 | 3 |
| MAJOR    | 8 | 1 | 7 | 0 | 0 | 16 |
| MODERATE | 7 | 3 | 15 | 1 | 1 | 27 |
| MINOR    | 14 | 0 | 11 | 0 | 1 | 26 |
| **Total**| **30** | **4** | **34** | **1** | **3** | **72** |

These issues are now resolved:
- **Number consistency:** 98.6% is now used throughout, and the 26 matched positives are counted the same way in E2 and E3.
- **External set:** the false claim that "every method called a majority" is gone.
- **E3 permutations:** every method now uses 2,000 permutations, as reported in the Methods.
- **Disclosures:** the SVM subsample is disclosed, and so is the PRGdb overlap audit.
- **Pre-registered RQ4 rule:** the rule is now stated in the text, with the reason it was replaced.
- **Dominant cluster:** the analysis that refits without the dominant cluster is reported in the text.
- **Reference hygiene:** the specific errors named in R02-10 and R11-15 are fixed.

The remaining MAJOR partial issues are:
- **R00-4:** PRGminer has not been checked against its published performance, and the PRGdb misses are not characterised.
- **R01-6:** non-receptor R genes are not discussed.
- **R02-1, R02-2, R02-3:** some citations are missing, and the text does not say why DREM, R-Predictor and WheatRPred were not evaluated.
- **R04-3:** there is no length-matched E3 and no sub-architecture baseline.
- **R04-6:** Table S3 still reports 5-cluster percentile CIs.

The one FATAL partial is **R11-1**. E5 adds a new consequence, but E3 is still underpowered, and whether the contribution is novel enough is for the editor to judge.

## New problems found while verifying

1. **The replacement E3 criterion is called "pre-registered" or "pre-specified", but it was set after the v2 E3 results were known.**
   - Where: Abstract L15 ("met the pre-registered criterion"), L55 ("Before these runs we fixed a second condition") and L87.
   - Timing: Amendment A7 was committed on 2026-12-01 at 21:37 (commit 0885523). By then several results already existed:
     - the v2 BLAST E3 AUROC of 0.845 (2026-11-30);
     - the `drop_dominant` statistic, committed on 2026-11-30 (6b407fc); A8 itself says it was "implemented since 6b407fc";
     - the reviewer's refit without the dominant cluster (R05: 0.616).
   - The A7 robustness condition uses `drop_dominant`, which BLAST was already known to pass (0.776 against a 95th percentile of 0.728).
   - Related: L31 and L67 say every change was "fixed before the revised results were seen". That is not true for A6, which says "after review cycle 2", or for A8, which says "after the A6 BLAST E3 run".
   - Fix: describe A6–A8 as post-hoc amendments made after the v2 results were seen.
2. **The size of the E3 Holm family does not match its description.**
   - L55 says "All 10 E3 tests … (six methods, two protocols)", but six methods × two protocols is 12.
   - The current family size is 10 (`E3.holm_family_size`, and the same for `E3_dropdom`), so BLAST p_holm = 0.005 is computed over 10 tests, not the 12 that A7 specifies.
   - This should resolve when the RF run lands. The quoted Holm p will then change to about 0.006, and every Holm value must be re-rendered.
3. **Table 4 and Figure 5 are out of date.**
   - `tables/table4_e3.md` and `figures/fig5_e3.png` show only BLAST and the length model.
   - Table 4 gives BLAST p_holm = 0.002, while the text and statistics give 0.005.
   - Table 4 has no protocol column, although its caption (L279) says "by protocol".
   - The Figure 5 legend (L265) says the points are ten-seed means, but the Methods (L55) and the plotted values use the seed-0 statistic. The legend also does not explain the "drop dominant cluster" crosses.
4. **Supplementary Table S5 is out of date.**
   - `supplementary/tableS5_e3_without_dominant_cluster.csv` lists only BLAST and length.
   - Its BLAST p_holm is 0.778, while `E3_dropdom.methods.blast_nn.cluster30.p_perm_holm` = 1.0.
   - L87 cites S5 for the drop-dominant results, including ESM2-35M at 0.38, which is not in S5.
5. **Supplementary Table S1 (chosen hyperparameters) is the v1 file.**
   - `supplementary/tableS1_hyperparameters.csv` still lists the dropped DPC-CNN.
   - It gives ESM2-35M C = 0.03, which is not in the v2 grid in `tableS1_grids.csv` (0.001, 0.01, 0.1, 1).
   - It reports one fixed configuration, which contradicts the nested tuning described at L51.
6. **The audit of 16 Frontiers in Plant Science articles is described wrongly.**
   - L23 describes them as "16 … articles that present sequence-based predictors", and L109 calls them "all 16 recent predictor papers".
   - In `tableS4_fps_predictor_audit.csv`, only 11 of the 16 articles are scored. The other 5 are R-gene, NLRome, secretome and miRNA papers marked NA.
   - Several of the 11 scored articles are not sequence-based predictors: maize expression, sweet-cherry methylation, a rice knowledge graph and a GRN model.
   - So "none used identity-clustered splits / domain-sharing negatives" partly rests on NA rows. No inclusion criteria or search date are given.
7. **The Abstract draws a conclusion the Results say the external set cannot support.**
   - L15: on distant R genes, "…so architecture detection generalises but immune-versus-developmental discrimination does not."
   - L99 states that the external set has no developmental receptors and "says nothing about immune-versus-developmental discrimination."
8. **The reproducibility claim overstates what `run_all.py` does.**
   - L71 says "A single command (run_all.py) reproduces every result, table and figure."
   - `run_all.py` and the `Makefile` never run E5 (`src/rprot/e5.py`, crop proteomes: Figure 7, Table 6), the S-A8 refit (the `E3_DROP_DOMINANT=1` environment flag), or the PRGdb overlap audit (`results/audit/ndev_in_prgdb.json`).
9. **The Arabidopsis share in the limitations is typed by hand and imprecise.**
   - L111: "about 86% of the developmental and matched-immune LRR receptors are from Arabidopsis".
   - Computed from `data/processed/rprot_proteins.tsv`: developmental 51/59 = 86%, immune 19/26 = 73%, combined 70/85 = 82%.
   - The number is not placeholder-bound. `check_numbers` passes it only because "86" appears somewhere in the results files.
10. **The E5 immune reference set of 516 proteins includes exact duplicates.**
    - L59, L95 and the Figure 7 legend give 516 = RefPlantNLR 415 + P_imm_exp 101 (`compute_statistics_v2.py:149`), counted before duplicates are removed.
    - The benchmark has 471 unique immune positives. The difference is not explained, and it slightly inflates the "immune set much larger" argument.
11. **Results L81 and L83 round in the favourable direction.**
    - "learned methods reached at least 0.99": RF on N_gen is 0.989.
    - "left the learned methods above 0.96": RF on N_gen_len is 0.957.
    - "ESM2 embeddings and BLAST stayed near 0.95": ESM2-35M is 0.913 and ESM2-8M is 0.914 on N_dev.
12. **The Abstract pairs two different statistics.**
    - L15: "fell to 0.62 (p 0.26)". The 0.62 is the ten-seed mean (0.616), but the p-value tests the seed-0 AUROC (0.609).
    - This is the mismatch R12-6 raised, which was fixed for the main result but not here.
13. **The Methods L51 description of the random protocol is still wrong.** It says developmental and dual-function receptors are "scored only when their cluster was in a test fold". Under random CV the unit is the protein, not the cluster (carried over from R04-15).
14. **Presentation problems remain.**
    - Figure 1 text still overflows its boxes.
    - Figure 4 is first cited (L23) before Figure 1 (L25).
    - Tables 3 and 4 are cited before Table 1, Table 6 before Table 5, and Table S4 before Tables S1–S3.
    - The TIFFs have no DPI tag.
    - The text cites "Duhan et al., 2025", but the reference has two authors (Duhan N, Kaundal R).
15. **Some outward-facing documents are inconsistent with the manuscript.**
    - `manuscript/cover_letter.md` says "no method separates immune from developmental receptors robustly", while the manuscript says BLAST met the robustness criterion. It also still uses "novel R genes".
    - `journal_selection/selected_journal.md:4` still names Plant Breeding.
    - `literature/matrix.csv` mixes comma- and tab-delimited rows.
16. **Pre-registered secondary analyses are still missing, and the gap is not disclosed.** PREREGISTRATION A1 item 8 (2026-11-30) promised these as "now computed and reported":
    - the 40/60/90% clustering sensitivity analysis;
    - MCC, Brier score and ECE;
    - Newcombe intervals;
    - RQ5 implied precision.

    None of them is in `statistics_v2.json` or the manuscript, and the manuscript does not list their absence as a deviation (see also R03-5 and R04-11).
17. **The pre-registration timestamps cannot be checked in this clone.** The local clone is shallow: its earliest commit is 2026-11-30 09:02, which is after the v1 release run. The "git timestamp is the proof" claims in PREREGISTRATION L2 and L64–69 therefore cannot be checked here and need checking on a full clone.
