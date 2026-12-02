# Reviewer R09 — Writing and presentation

Manuscript: "The PRGminer resistance-protein predictor and retrained sequence classifiers flag developmental receptors as plant immune receptors"
Target: Frontiers in Plant Science (Plant Bioinformatics), Original Research
Focus (R09): structure, logic, ambiguity, terminology, number/number consistency across abstract/results/tables/figures/captions, figure and table quality, citation order, title, journal compliance, citation accuracy spot-check, real_reviewer_patterns coverage.

## Summary judgement
This is a well-organised, carefully hedged negative-result/benchmark paper. The scientific content is largely outside my remit, but as a writing-and-presentation review the manuscript is in good shape with a small number of concrete, fixable defects. The two that must be fixed before acceptance are a hard journal-compliance breach (abstract length) and an internal inconsistency in how the E3 multiple-comparison family is described (and the corresponding missing Table 4 row). Nothing I found is fatal. My recommendation is Minor revision on presentation grounds; the overall decision will be driven by the methodological reviewers.

## Read-only tool output
- `python scripts/style_lint.py` → STYLE_LINT: PASS. (`significant` occurrences: 0; sentences=242, mean_len=35.5, sd=22.3.)
- `python scripts/check_numbers.py` → CHECK_NUMBERS: PASS. (typed numbers: 48; not traceable: none.) The one `[[MISSING ...]]` token (random-forest E3) is the known pending value and is excluded per the brief.

So the automated number-tracing is clean: every typed number traces to a results file. The issues below are about *consistency of prose, structure and compliance*, which those scripts do not check.

## Structure / journal compliance (author_guidelines.md)
- **Section order correct**: Abstract, Introduction (no subheadings), Materials and Methods, Results, Discussion, Conclusion. Good.
- **Main text word count** ≈ 7,800 words (Introduction→Discussion/Conclusion), well under the 12,000 limit. Good.
- **Keywords**: 8 (within 5–8). Good.
- **Mandatory statements** all present and compliant: Data Availability, Ethics (states no approval required for public plant data), CRediT Author Contributions, Funding, Conflict of Interest, Acknowledgments, and a Generative-AI statement that names system/version/model/source in both Acknowledgments and Methods. Good — this is a common Frontiers rejection trigger and the authors handled it correctly.
- **Figures**: all eight supplied as 300-dpi RGB TIFF plus PNG; widths 80–181 mm (within the 85/180 mm single/double-column envelope; Fig 3/6/7/8 at 179–181 mm are at the 180 mm limit, acceptable). Panels labelled (A)/(B), axes carry units. Good.
- **R09-1 (MAJOR)**: Abstract is **422 words**, over the 350-word hard limit the guidelines set, and is a single dense block. Must be cut by ~70+ words.
- **R09-4 (MODERATE)**: The guidelines require the **first page to state word count and the number of figures and tables**; no such statement appears. Add it.

## Number / logic consistency (abstract ↔ results ↔ tables ↔ figures ↔ captions)
I cross-checked the headline numbers; the great majority are internally consistent:
- 68/69 developmental called R = 98.6%, 4.4% generic, difference 94.2% (Table 2, Fig 2) ✓
- architecture AUROC 0.994, length 0.953 (Table 3) ✓
- BLAST within-LRR 0.845 / Holm p 0.005; refit-without-cluster 0.609 / p 0.259 (Table 4, Table S5); dominant cluster 48 of 85 ✓
- external ESM2-35M 0.957≈96%, BLAST 0 (Table 6) ✓
- 22,595 crop R calls (sum of five crops, Table 5); developmental share 24–37%, Arabidopsis 30% ✓
- E6: dipeptide shuffle 434/540 identical, max |ΔP|=0.086, 99% NLRs still R after domain deletion, R-share 99%→51% on composition scramble (Table 7) ✓
- Proteome 1,855 calls, 674 (36%) no-receptor/kinase; 705/729 receptor-architecture (Fig 6) ✓

Two genuine defects:
- **R09-2 (MAJOR)**: The E3 Holm family is described three contradictory ways — Methods: "All 10 E3 tests that were run (six methods, two protocols)" (but 6×2 = 12, not 10); Revisions: "Holm correction over all twelve tests"; Results: "family of 10 tests". **Table 4 contains only 5 methods (10 rows); the AAC+DPC random-forest row is absent** (its E3 value is the pending `[[MISSING]]` token). The reported Holm-adjusted p-values were computed over 10 tests, so the "six methods"/"twelve tests" wording is wrong and the conclusion "no learned method passed" is asserted while one learned method's E3 row is not shown. Reconcile the stated family size with the table, and either render the RF row or state explicitly that RF E3 is pending and excluded from the family.
- **R09-3 (MODERATE)**: Two Arabidopsis proteomes are used without signposting — 28,880 genes / 1,855 calls / 705-of-729 (Results §"Consequences at proteome scale", Fig 6) versus the 27,329-protein one-protein-per-gene proteome / 1,718 calls (Table 5, Fig 7). A reader comparing Fig 6 and Table 5 sees two different Arabidopsis call counts with no explanation. Add one sentence distinguishing "longest-isoform (28,880)" from "one-protein-per-gene (27,329)".

## Citation order
- Figures cited 1→8 in order; Tables 1→7 in order. Good.
- **R09-5 (MODERATE)**: Supplementary tables are out of order — **S7 is first cited (alongside Table 3) before S4, S5 and S6**. Reorder citations or renumber.

## Terminology
Terminology is handled carefully and consistently: "R protein / resistance gene / immune receptor" are used deliberately (the Introduction explicitly notes not every R gene is a receptor); tier names (generic / length-matched / developmental / dual-function) and protocol names (random, cluster-disjoint/"cluster30") are stable; "hard negative"/"shortcut" used consistently. No action needed beyond the minor title point (R09-11).

## Figure and table quality (all figures/*.png inspected)
- Fig 1–7 are clear and legible. Fig 3 small-multiple and Fig 7 stacked bars read well.
- **R09-9 (MINOR)**: Fig 8 box plots set "outliers hidden"; this hides exactly the 0.086 max dipeptide-shuffle change the text cites, so the figure under-shows the key evidence. Consider overlaying points or stating outliers are hidden in-figure.
- **R09-10 (MINOR)**: Fig 5 annotation text crowds the points; tighten the legend.

## Reference list
- **R09-6 (MODERATE)**: Formatting is mostly Harvard-consistent, but Holm (1979) and Pedregosa (2011) use different punctuation and a URL instead of a DOI, and **Paul et al. (2026) has an empty journal field ("**")**. Clean these up.
- **R09-8 (MINOR)**: Smith et al. 2025 (Resistify, a classifier) is cited among "genome-wide NLR catalogues… hundreds of plant genomes", where it does not fit; the two atlases (Martin 2023; Li 2023) already carry that claim.
- **R09-7 (MODERATE)**: the Discussion sentence stacking Sekhwal 2015 / Osuna-Cruz 2018 (DRAGO 2) / Li 2016 (RGAugury) with "as in… as implemented… applies directly" is grammatically tangled; split it.

## Citation accuracy spot-check (>20 checked)
I verified DOIs in manuscript/references/references.md against Crossref (api.crossref.org), DataCite and Europe PMC / arXiv abstracts. All resolve and titles match. Claim-level checks (sentence vs source):
1. PRGminer (Duhan & Kaundal 2025) — 95.72% independent accuracy ✓ matches "95.7% on an independent split".
2. Gahlot 2025 (PlantDRPpred) — "none >40% similar to training" ✓ supports "only PlantDRPpred evaluated at 40% identity".
3. Andolfo 2022 — full-length homology (HRP) identifies NB-LRR well ✓.
4. Liu 2017 — LRR-RLKs diversified into developmental roles ✓.
5. Dublino 2026a (DREM preprint) — learns compositional properties, MCC 0.938 vs PRGminer 0.820 ✓ (manuscript's "reports a learned signal on a larger set" is a fair, appropriately hedged reading).
6. Dublino 2026b (PRGdb 5.0) — reference set grew 199→462; DREM prioritisation layer ✓.
7. Brabham 2025 (Nat Plants) — expression signature + high-throughput transformation/phenotyping ✓.
8. Smith 2025 (Resistify) — NLR classifier; ✓ as "makes architecture explicit" (but mis-placed in the catalogue sentence, R09-8).
9. Liu 2026 / R-Predictor (kiag276) — ESM-LRR, 15 domain topologies ✓.
10. Kourelis & van der Hoorn 2018 — nine R-protein mechanisms; not all receptors ✓.
11. Thumuluri 2022 (DeepLoc 2.0) — homology-partitioned PLM eval ✓.
12. Kapoor & Narayanan 2023 — leakage/reproducibility ✓.
13. Joeres 2025 (DataSAIL) — leakage-reduced splitting ✓.
14. Paul 2026 — AMP homology (0.067 MCC) + length (0.115 MCC) bias ✓ supports the shortcut-learning parallel.
15. Bernett 2026 (arXiv 2609.10193) — PPI dataset shortcuts/bias ✓ (DataCite confirms authors/title; Crossref does not index this arXiv DOI, DataCite does).
16. Rafailidis 2026 (Protify) — homology leakage in pLM eval ✓.
17. Martin 2023 (NLRscape) — >80,000 NLR sequences ✓.
18. Li 2023 (PlantNLRatlas) — 100 genomes ✓.
19. ResCap (Kushwaha 2021) — SVM R-gene pipeline ✓.
20. WheatRPred (Pandey 2026) — CNN/BiLSTM/Transformer, 95–97% ✓.
21. Song 1995 (Xa21), Zipfel 2006 (EFR), Gómez-Gómez 2000 (FLS2) — canonical, correct ✓.
22. Dhiman 2023 — rice deep-learning R-protein preprint ✓.
No substantive misattributions found; the only citation defect is placement (R09-8) and formatting (R09-6).

## real_reviewer_patterns.md coverage (writing/clarity items, #34–#35 and cross-cutting)
- #35 Clarity/terminology/limitations: terminology is consistent; a dedicated 8-point Limitations block is present; density is high but not excessive — the two clarity defects are R09-3 (two proteomes) and R09-7 (tangled sentence), plus the over-long abstract (R09-1). Addressed.
- #34 Overclaiming: claims are heavily and appropriately hedged ("receptor inventories", "upper bound", "absence of evidence", "exploratory"); I did not find language asserting the tools "do not work" — the authors quantify the drop and state conditions, exactly as the pattern advises.
- #31–#33 Reproducibility/methods specification: versions, thresholds, seeds, run_all.py and a script-inserted-numbers pipeline are all documented — strong for a Frontiers submission.
- #20–#23 Statistics presentation: CIs, permutation nulls, minimum detectable effect, bootstrap and MCC are reported and legible.
The writing-relevant patterns are well covered; my findings are refinements, not category failures.

## Why not more MAJOR/MODERATE issues
I report 2 MAJOR + 5 MODERATE (+4 MINOR). I do not manufacture more because, on the presentation axis, the manuscript is genuinely clean: style_lint and check_numbers both pass, the mandatory-statements and Generative-AI compliance (usual Frontiers failure points) are fully met, terminology is deliberate and stable, citation order of figures/tables is correct, and a >20-citation accuracy check turned up only placement/formatting defects rather than misreadings. The substantive scientific risks (E3 fragility, label scarcity, circularity of architecture signal) are real but fall to the methods/stats reviewers, and the authors already foreground them in Limitations.

## Scores (1–10)
- Novelty: 6
- Rigour: 7
- Statistics: 7
- Reproducibility: 9
- Clarity: 7
- Journal fit: 7

## Recommendation
Minor revision (presentation). Required before acceptance: fix the abstract length (R09-1) and the E3 family-size inconsistency + missing Table 4 row (R09-2); the remaining MODERATE items (two-proteome signposting, first-page counts, supplementary citation order, reference formatting, tangled sentence) are quick edits.
