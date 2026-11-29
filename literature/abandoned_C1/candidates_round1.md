# E.2 Candidate research directions (target: Frontiers in Plant Science; drafted 2026-11-29)

Constraints: computational only, public reusable data, CPU (4 cores, 15 GB RAM, no GPU), one session per unit of work.
Scores 1-5 (higher = better): Imp = importance, Gap = gap reality, Nov = novelty opportunity, Data = public data adequacy,
Feas = compute feasibility, Leak = low leakage risk, Inc = low risk of being incremental, Fit = journal fit.
Total = unweighted sum (max 40). Evidence for "closest work" is in literature/search_log.csv (OpenAlex/Europe PMC queries, 2026-11-29).

| # | Direction | Closest existing work | Public data | Baselines | Gap / novelty opportunity | Compute | Main reviewer objection | Imp | Gap | Nov | Data | Feas | Leak | Inc | Fit | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | Distribution-free (conformal) prediction intervals and FDR-controlled line selection for genomic prediction under realistic breeding shifts (new families, new years/environments, unrelated populations) | PGS calibrated intervals in human genetics (Hou et al. 2024 Nat Genet; PredInterval 2025); conformal selection in drug discovery (Jin & Candès 2023; Bai et al. 2025 JCIM); BNN uncertainty for GP (TAG 2026). No plant-breeding conformal study found (Europe PMC: 2 hits, both reviews) | SoyNAM (CRAN; 5,590 RILs, 40 families, 18 env), CIMMYT wheat 599 (BGLR), EasyGeSe (Zenodo, CC-BY; 8 plant datasets) | GBLUP/BayesB model-based PEV intervals, quantile regression, bootstrap, split conformal, CQR | Coverage of model-based and standard conformal intervals under non-exchangeable breeding splits is unmeasured; relatedness-aware conformal + conformal selection for advancement decisions is new to plant breeding | Low (ridge/GBLUP, minutes) | "Intervals are a statistics exercise; breeders select on ranks" -> answered by selection/FDR component | 4 | 5 | 5 | 5 | 5 | 4 | 4 | 4 | 36 |
| C2 | Genomic prediction across families/years: a leakage-audited benchmark showing random-CV inflation | Many (Riedelsheimer 2013; Lorenz & Smith 2015; EasyGeSe 2025 uses random CV) | SoyNAM, wheat, EasyGeSe | GBLUP, RF, XGBoost | Inflation known qualitatively; benchmark across 8 crops partly new | Low | "Known since 2012" | 3 | 3 | 2 | 5 | 5 | 5 | 2 | 4 | 29 |
| C3 | Tabular foundation models (TabPFN) for genomic prediction under shift | bioRxiv 2026 "Is the Bitter Lesson coming to genomic prediction?" | EasyGeSe | GBLUP, XGBoost | Very recent preprint already claims parity; our angle would be shift | Medium (TabPFN CPU slow, 10k-sample cap) | Redundant with 2026 preprint | 3 | 2 | 2 | 5 | 3 | 4 | 2 | 3 | 24 |
| C4 | Shortcut learning in plant-disease image datasets (PlantVillage->field) | Noyan 2022; 2026 arXiv grape-shortcut; 2026 Research Square leakage-audited apple/maize; 2026 frozen foundation features | PlantVillage, PlantDoc | CNNs/ViTs | Crowded in 2026; GPU desirable | High | "Already shown several times" | 4 | 2 | 2 | 4 | 2 | 3 | 2 | 4 | 23 |
| C5 | Transferability of leaf-spectra (PLSR) trait models across species/sites with calibrated uncertainty | Plant Phenomics 2025 PLSR transferability; RSE 2025 transfer learning; EarthArXiv 2025 Bayesian UQ | EcoSIS spectral libraries | PLSR, GPR, 1D-CNN | Transferability studied 2025; UQ partly | Low | Partial overlap with 2025 papers | 4 | 3 | 3 | 4 | 5 | 3 | 3 | 4 | 29 |
| C6 | Leave-study-out evaluation of plant stress transcriptome classifiers | Few direct; many within-study ML papers | GEO/SRA Arabidopsis stress series | RF, LR, CNN | Real gap but heavy curation; label heterogeneity | Medium (download/curation) | Label noise across studies | 3 | 4 | 3 | 3 | 3 | 4 | 3 | 4 | 27 |
| C7 | DNA language-model embeddings for cross-species promoter activity | PlantCaduceus PNAS 2025; Nat Commun 2026 bidirectional promoters | Ensembl Plants, STARR-seq | AgroNT, k-mer | GPU needed; crowded | High | Compute | 4 | 2 | 2 | 4 | 1 | 3 | 2 | 4 | 22 |
| C8 | Spring phenology: process-based vs ML under climate extrapolation | PhenoFormer (MEE 2025) | PEP725 (registration) | Process models | Data licence requires registration; crowded | Low | "PhenoFormer did this" | 4 | 2 | 2 | 3 | 5 | 3 | 2 | 3 | 24 |
| C9 | G x E yield prediction for unseen environments with enviromics (G2F) | Many G2F competition papers (Genetics 2024; TAG 2024; G3 2026 stacked enviromic) | G2F (CyVerse) | GBLUP+EC, XGBoost | Very crowded 2023-2026 | Medium | Incremental | 4 | 2 | 2 | 5 | 4 | 3 | 2 | 4 | 26 |
| C10 | Plant NLR/resistance-gene prediction with protein language models | PRGminer (FPS 2025); Plant Physiol 2026 | NLRscape, UniProt | HMMER, PRGminer | PLM inference heavy on CPU; crowded | Medium-high | Homology leakage | 4 | 2 | 2 | 4 | 2 | 2 | 2 | 4 | 22 |
| C11 | Wheat-head detection domain generalisation (GWHD) | Many YOLO variants | GWHD 2021 | YOLO | GPU required; engineering | High | Engineering only | 3 | 2 | 2 | 4 | 1 | 3 | 1 | 3 | 19 |
| C12 | Training-set optimisation for unseen families with conformal coverage targets | CDmean/PEVmean (Rincent 2012; Isidro 2015) | SoyNAM, wheat | CDmean, random | Could be follow-up to C1 | Low | Narrow | 3 | 3 | 3 | 4 | 5 | 4 | 3 | 4 | 29 |
| C13 | Genomic prediction of plant phenotypic plasticity (reaction norms) with uncertainty | EnvRtype; FW regression papers | SoyNAM, G2F | FW, GBLUP-GxE | Moderate gap | Low-medium | Incremental | 3 | 3 | 3 | 4 | 4 | 4 | 3 | 4 | 28 |
| C14 | Detecting out-of-distribution breeding candidates (genotype novelty scores) before prediction | Scutari 2016 genetic distance vs accuracy; applicability-domain literature | SoyNAM, EasyGeSe | Mean relatedness, PCA distance | Partial overlap with C1 | Low | "Relatedness already predicts accuracy" | 3 | 3 | 3 | 5 | 5 | 4 | 3 | 4 | 30 |
| C15 | Multi-trait genomic prediction with joint conformal regions for index selection | Mul-PheG2P (New Phytol 2026); multivariate conformal (ICML 2025) | SoyNAM, rice 44K | MT-GBLUP | Narrow, complex | Low | Too statistical for readers | 3 | 4 | 4 | 4 | 4 | 4 | 3 | 3 | 29 |
| C16 | Hyperspectral/phenomic prediction vs genomic prediction across years | Grapevine phenomic prediction 2022; many | Few public paired datasets | GBLUP | Data scarcity | Medium | Data | 3 | 3 | 3 | 2 | 4 | 3 | 3 | 4 | 25 |

## Ranking (Total): C1 36; C14 30; C2 29; C5 29; C12 29; C15 29; C13 28; C6 27; C9 26; C16 25; C3 24; C8 24; C4 23; C7 22; C10 22; C11 19.

## E.3 Kill test (top 3 by score, plus the tie group where relevant)

### C1 — Conformal intervals and FDR-controlled selection for genomic prediction under breeding shifts
- Only a combination of known parts? Partly: split conformal, CQR, weighted conformal and conformal selection exist in statistics. The contribution is (i) a measured failure (coverage of model-based GBLUP/Bayesian intervals and of standard conformal under the splits breeders actually face: new family, new year/environment, distant population), and (ii) a relatedness-aware calibration scheme whose weights come from the genomic relationship matrix, plus (iii) conformal selection for line advancement with FDR control. Item (ii) and (iii) are absent in plant breeding (Europe PMC 2026-11-29: 2 hits for "conformal prediction" AND "genomic selection", both reviews). Survives, conditional on (ii) being a genuine mechanism rather than a re-labelled weighted conformal: it must be tested against standard weighted conformal with density-ratio weights.
- Does a simpler method get the same result? Possible: a Mondrian/stratified split conformal by family, or simple variance inflation, might match. These are pre-registered baselines; if they match, the honest finding (which simple fix suffices) is still useful to breeders. Survives.
- Gap real or constructed? Real: GP papers report Pearson r and almost never interval coverage; breeders act on point predictions for selection, and uncertainty in new families is the main known failure (Lorenz & Smith 2015; Scutari et al. 2016).
- Dataset too small or leaky? SoyNAM has 5,590 lines in 40 families and 18 environments; wheat 599 lines; EasyGeSe adds 6 more plant datasets. Leakage risk: phenotype BLUEs computed across environments (must recompute within training environments for leave-year-out), and duplicated parents. Manageable.
- Will the gain survive statistics? Coverage is a binomial quantity estimated over thousands of test lines and repeated splits; differences of 5-15 points in coverage under shift are measurable with CIs. Selection FDR is checkable empirically over repeated splits.
- Generalise beyond one dataset? Yes by design: 3 crop species in development, plus locked external datasets.
- Research or engineering? Research: it measures when a breeding decision rule's uncertainty is trustworthy and why (relatedness).
- Enough depth? Yes: coverage audit, method, selection application, ablations, mechanism (coverage vs relatedness), multiple crops.
VERDICT: PASS.

### C14 — OOD genotype novelty scores before prediction
- Combination of known parts? Mostly yes; Scutari et al. (2016) already relate genetic distance to accuracy, and applicability-domain scores are standard in QSAR.
- Simpler method? Mean genomic relationship to the training set is the obvious and probably sufficient score.
- Gap: weak; partially subsumed by C1's mechanism analysis.
- Depth: thin for a full article.
VERDICT: FAIL (absorbed into C1 as its mechanism analysis).

### C2 — Leakage-audited benchmark of random-CV inflation
- Combination of known parts / gap real? The inflation of random CV relative to across-family or across-year prediction has been shown repeatedly since 2012. A broader benchmark is engineering-flavoured and incremental.
VERDICT: FAIL (incremental).

### C5 — Leaf-spectra PLSR transferability with UQ (tie group)
- Gap real? Two 2025 papers (Plant Phenomics; RSE) addressed transferability; a 2025 preprint addressed Bayesian UQ. Remaining gap is narrow.
VERDICT: FAIL (too close to 2025 work).

### C12 / C15 (tie group)
- C12 depends on C1's machinery and would be a follow-up; C15 is narrow and statistically heavy for the readership. Both FAIL as standalone directions; C15's multi-trait aspect is noted as future work.

Surviving candidate: C1. Sibling check (STATE/siblings.md, 2026-11-29): no sibling has chosen a topic; C1 is in plant quantitative genetics, a domain unlikely to be the default for siblings. Selected: C1.
