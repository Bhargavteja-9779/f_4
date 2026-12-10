# Review R10 — Associate Editor (editorial lens: scope, integrity, reproducibility, completeness, presentation)

Manuscript: "Resistance-protein predictors flag developmental receptor kinases as plant immune receptors"
Target: Frontiers in Plant Science, Original Research (revised manuscript, cycle 2).
Stance: reject unless the manuscript proves itself. Verified against results/statistics_v2.json, tables/*, figures/*, the pre-registration and amendments A1–A7, data provenance, and the real-reviewer-pattern checklist.

## Summary judgement

This is an unusually rigorous and honest negative-result/benchmark paper, and it largely proves itself. Pre-registration is dated and committed before results, amendments A1–A7 are disclosed with reasons, the number-traceability check passes (38/38 typed numbers resolve to machine files), data carry SHA-256 checksums, cluster-disjoint splits are used with residual leakage quantified honestly (frac of positives/dev receptors with a cross-fold hit at 30% identity = 1.00, disclosed), negative controls are strong (length-matched and architecture-matched), the E3 leave-one-cluster-out jackknife is genuinely the RETRAIN version (verified in scripts/e3_jackknife_retrain.py: the cluster is removed from the subset before CV and tune=False), the AI-use disclosure is Frontiers-compliant (name, version, model, source, in both Methods and Acknowledgements), and the spot-checked references resolve to legitimate registrants (PRGdb 5.0 → NAR; DREM/Protify → bioRxiv). All six figures (PNG + TIFF) and five tables exist, are legible and match the text. The title is supported by the data (98.6% of developmental receptors called R, including BRI1 and CLV1).

Against that backdrop I find no FATAL flaw, but two genuine MAJOR problems and several MODERATE ones that must be fixed before acceptance.

The single most serious issue (R10-1): the paper's central honest claim — that learned features "stayed inside their nulls" and "did not exceed the subclass-permutation null" — is contradicted by its own reported statistic for ESM2-35M. By the pre-registered A6 rule the comparison statistic is the seed-0 fold-weighted AUROC (obs_seed0 = 0.7937), and the ESM2-35M null 95th percentile is 0.7897, with p_perm_seed0 = 0.0425 (< 0.05 nominal). So ESM2-35M nominally EXCEEDS its null; Table 4 and Figure 5 both show this (0.794 > 0.790; the orange "observed" dot sits on/over the band edge), yet the Results and Discussion prose twice assert the opposite. The result is non-significant only after Holm correction (p_holm = 0.212) and the 10-seed mean (0.779) falls just inside. The conclusion ("undecided whether a learned signal exists") survives, but the flat claim as written is false and must be stated honestly.

## Issues

### MAJOR

- **R10-1. ESM2-35M exceeds its permutation null; prose claims the opposite.** The Results ("the learned features stayed within a permutation null"; "The learned methods stayed inside their nulls (ESM2-35M 0.794 …)") and Discussion ("the composition and language-model predictors did not exceed the subclass-permutation null, so they add nothing beyond architecture and homology") contradict the paper's own numbers: for ESM2-35M, obs_seed0 = 0.7937 > null_q95 = 0.7897, p_perm_seed0 = 0.0425 (statistics_v2.json E3; Table 4). By the A6-registered rule the compared statistic is obs_seed0, so the model nominally clears its null. Fix: state that ESM2-35M exceeds its null nominally at seed-0 (p = 0.042) but not after Holm correction (p_holm = 0.212) and not on the 10-seed mean; adjust the sentences in Results and Discussion accordingly. This touches the central claim, so it is a revise-before-accept condition. needs_experiment: n.

- **R10-2. The keystone external result is not reproducible.** The external PRGdb 5.0 generalisation (ESM2-35M 96% vs BLAST 0% at <40% identity; Table 5; abstract) is the paper's "mirror-image" pillar and is reported as a single logged access to an untouched set. But the raw input `data/raw/prgdb/PRGdb5_ReferenceResistanceGenes.fasta.gz` (read in src/rprot/sets.py) is NOT downloaded by scripts/get_data_rprot.py and is NOT in data/checksums_rprot.sha256 (which lists PRGdb 4.0 only). An independent reader following the stated pipeline cannot obtain or verify this file, so the most important external claim cannot be regenerated. This is a reproducibility defect by the paper's own standard. Fix: add a documented URL/accession and SHA-256 for the PRGdb 5.0 reference set to the download script and checksum manifest, or deposit the exact file in the archive. needs_experiment: n.

### MODERATE

- **R10-3. Permutation-null reporting is inconsistent and partly inaccurate.** Methods ("Immune versus developmental receptors") says "500 permutations"; Results says "2,000 permutations"; the actual counts (statistics_v2.json; A7) are 2,000 for BLAST/ESM2-8M/ESM2-35M/length and 200 for the random forest and SVM. Pre-registration A7 is itself self-contradictory (states 500, then the A7 note states 200). Also "a null centred near 0.68" over-generalises: null means are BLAST 0.577 and length 0.420, not ~0.68. Fix: state the per-method permutation counts, reconcile Methods/Results/A7, and describe the method-specific nulls rather than a single centre. needs_experiment: n.

- **R10-4. Unresolved placeholders and an unconfirmed data licence undercut the Data Availability / reproducibility statement.** REPOSITORY_URL_PLACEHOLDER, DOI_PLACEHOLDER, AUTHOR/AFFILIATION/CORRESPONDENCE and FUNDING placeholders remain; the reproducibility and data-availability claims therefore cannot be checked at review. DATASETS.md flags PRGdb reuse terms as "not explicitly stated … HUMAN TO CONFIRM," yet the Data Availability Statement asserts "All data are public" without stating a PRGdb licence — the legal reusability of the external positives is unconfirmed. Fix: supply the repository/archive link before acceptance and state the PRGdb licence (or cite its terms of use) explicitly. needs_experiment: n.

- **R10-5. data/DATASETS.md is stale and misstates the v2 benchmark.** The dataset reference table still shows v1 numbers and definitions: P_imm_exp 54 (v2 = 64), N_dev 68 (v2 = 69), N_gen "10,000 sample" (v2 = 9,567), immune term GO:0098542 (v2 = GO:0006952), and "IEP included under … development terms" (A1 excludes IEP). It also omits D_dual (17) entirely. A reader relying on this provenance table gets the wrong composition. Fix: regenerate DATASETS.md for the v2 benchmark and reconcile with Table 1 and the pre-registration. needs_experiment: n.

- **R10-6. Frontiers first-page/section requirements and scope targeting are incomplete.** The author guidelines (journal_selection/author_guidelines.md) require the first page to state the word count and the number of figures and tables; the manuscript states neither. The target specialty section is not named in the manuscript, and the guidelines file's own "Target: Plant Breeding" (plus leftover genomic-selection / "multi-environment trial data" text) does not fit this bioinformatics benchmark — the correct home is Plant Bioinformatics (or Technical Advances in Plant Science). Fix: add the first-page counts (main text ≈ 4,840 words, within the 12,000 limit; abstract 304 words, within 350; 6 figures, 5 tables), name the correct section, and correct the scope note. needs_experiment: n.

### MINOR

- **R10-7. Reference-list and in-text citation slips.** "(Duhan et al., 2025)" is used for a two-author paper (should be "Duhan and Kaundal, 2025"); the BLAST reference is truncated to a single author ("Altschul S (1997)"); PRGdb 4.0 is dated 2021 in the reference list but 2022 in DATASETS.md (NAR vol 50 is 2022); several entries contain mojibake (e.g. Cesari et al. "â€œintegrated decoyâ€"). Fix: correct author lists, year, and encoding. needs_experiment: n.

- **R10-8. The one counter-point rests on an unrefereed preprint.** The central hedge ("whether a learned signal beyond homology exists is undecided … which a recent larger-scale model argues it does (Dublino et al., 2026a)") leans on DREM, a bioRxiv preprint from the PRGdb group (verified: 10.64898/… → bioRxiv), as does Rafailidis et al., 2026 (Protify). This is disclosed and legitimate, but the manuscript should flag that this counter-evidence is not yet peer-reviewed. needs_experiment: n.

- **R10-9. Minor numeric looseness.** Results states "ESM2 embeddings and BLAST stayed near 0.95" against developmental receptors, but ESM2-35M/8M are 0.913/0.914 (≈0.91) in Table 3; call these ≈0.91. needs_experiment: n.

## Pattern-checklist cross-reference (REVIEW/real_reviewer_patterns.md)

The manuscript already addresses the high-frequency patterns well: homology-leakage control with quantified residual (#10, #13, #14); strong simple/homology baselines run on the same splits (#15); SOTA competitor PRGminer run as distributed plus retrained representatives (#16, #18); nested tuning on inner folds only (#12); bootstrap CIs, seeds, Holm-corrected paired tests (#20); proteome-scale deployment with base-rate caveat (#27); explicit limitations (#35); error/biology interpretation of false positives (#28); avoids circular validation by construction and says so (#29). Residual gaps map to my issues above: identity-bin stratification histogram is described in prose but not shown as a figure (#11 — minor, optional); taxonomic bias (#7) is disclosed (≈86% Arabidopsis in the LRR contrast, limitation 7). No pattern is left unacknowledged.

## Scores (1–10)

- Novelty: 6 — a well-positioned re-evaluation/negative result; valuable and clearly framed, but incremental by genre.
- Rigour: 7 — pre-registration, nested tuning, verified retrain jackknife, honest leakage accounting; docked for R10-1 and R10-2.
- Statistics: 7 — bootstrap, permutation nulls, Holm, CIs throughout; docked for the misreported null comparison (R10-1) and inconsistent permutation counts (R10-3).
- Reproducibility: 6 — run_all.py, checksums, passing number-check, seeds, quick mode; docked for the unprovisioned/unchecksummed external set (R10-2), placeholders (R10-4) and stale DATASETS.md (R10-5).
- Clarity: 7 — dense but well-structured, honest, legible figures; minor numeric looseness and permutation-count confusion.
- Journal fit: 6 — a validity-focused negative-result benchmark is acceptable for Frontiers (Plant Bioinformatics / Technical Advances); docked for missing first-page counts, unstated section, and the mis-targeted guidelines note.

## Recommendation: MAJOR REVISION

Editorial decision: I am NOT accepting in the present form and NOT rejecting; this is a fundamentally sound, defensible and close-to-publishable study that requires a major revision confined to two revise-before-accept conditions (R10-1: correct the ESM2-35M-vs-null overclaim and report it honestly; R10-2: make the external PRGdb 5.0 set downloadable and checksummed so the keystone generalisation result is reproducible) plus the MODERATE documentation, licence, placeholder and formatting fixes — none of which requires new experiments, after which I expect to accept.

Issue count: FATAL 0, MAJOR 2, MODERATE 4, MINOR 3 (MAJOR+MODERATE = 6, above the threshold of 5).
