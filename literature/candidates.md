# E.2 Candidate research directions — ROUND 2 (2026-11-29, after C1 was withdrawn for sibling overlap)
Target journal unchanged: Frontiers in Plant Science. Exclusions (E.2b): conformal/uncertainty methods for genomic prediction or selection; datasets EasyGeSe, SoyNAM, G2F (siblings f_1, f_3); AST/microbiology (f_2).
Round-1 list and kill test: literature/abandoned_C1/candidates_round1.md. Access tests run 2026-11-29: UniProt REST 200, EBI Pfam FTP 206, Zenodo 200, HuggingFace 307->200, raw.githubusercontent 206; github.com 403 (proxy); CIMMYT Dataverse search requires login; EcoSIS unreachable (sibling report).
Scores 1-5: Imp, Gap, Nov, Data, Feas, Leak (low leakage risk), Inc (low incremental risk), Fit. Total max 40.

| # | Direction | Closest work (searched) | Data | Imp | Gap | Nov | Data | Feas | Leak | Inc | Fit | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Homology- and domain-controlled re-evaluation of plant disease-resistance (R) protein predictors; can sequence classifiers separate immune from developmental receptors? | prPred (FBB 2021), prPred-DRLF (Proteomics 2021), PEC-stacking (FPS 2022), PlantDRPpred (Proteomics 2024; 40% identity validation), PRGminer (FPS 2025; 98.75% accuracy), WheatRPred (2026); homology NLR prediction (Plant J 2022); generic homology-leakage audits (Protify 2026) — none plant-R-specific with domain-matched negatives | RefPlantNLR (Zenodo, 415 validated NLRs), UniProt Swiss-Prot plant proteins, PRGdb, published tool datasets (raw GitHub), Pfam | 4 | 5 | 4 | 5 | 4 | 5 | 4 | 4 | 35 |
| R2 | Environment-invariant phenomic (NIRS) prediction across environments via calibration transfer (EPO, di-PLS) | Rincent 2018 G3; Robert 2022 TAG; wavelength heritability (rapeseed 2026 preprint); EPMC: 0 hits for calibration transfer in phenomic selection | Rincent wheat (2 env, grain+leaf) and poplar (2 sites) only (Etalab-2.0); no third spectral dataset found openly | 4 | 4 | 4 | 2 | 5 | 4 | 3 | 4 | 30 |
| R3 | Spatial field-trend models (SpATS P-splines, AR1xAR1, kriging/GP, ML) evaluated by held-out-plot prediction across dozens of public trials | Rodriguez-Alvarez 2018; Velazco 2017; many comparisons | agridat (CRAN) trials | 3 | 2 | 2 | 4 | 5 | 4 | 2 | 4 | 26 |
| R4 | Time-split evaluation of Arabidopsis gene-function prediction (GO) | CAFA; many | GOA dated annotations | 3 | 2 | 2 | 4 | 4 | 4 | 2 | 3 | 24 |
| R5 | Plant lncRNA identification tools under phylogenetic-distance splits | PLncPRO, CPC2, LncFinder benchmarks exist | Ensembl Plants, GreeNC | 3 | 3 | 3 | 3 | 4 | 3 | 3 | 4 | 26 |
| R6 | Spring phenology models under warm-year extrapolation (USA-NPN) | PhenoFormer 2025 | USA-NPN API | 3 | 2 | 2 | 4 | 4 | 3 | 2 | 3 | 23 |
| R7 | Crop-wild-relative niche models with spatial-block CV | many SDM papers | GBIF + WorldClim | 3 | 2 | 2 | 4 | 4 | 3 | 2 | 3 | 23 |
| R8 | ML vs process (Farquhar/Medlyn) leaf gas-exchange models across unseen species | JGR-B 2025 differentiable PIML photosynthesis; many LSM papers | global A/Ci and gs databases (figshare; access unverified) | 4 | 3 | 3 | 3 | 4 | 3 | 3 | 4 | 27 |
| R9 | DAP-seq TF-binding sequence models: cross-TF-family generalisation | many DL cistrome papers | GEO GSE60143 | 3 | 2 | 2 | 4 | 2 | 3 | 2 | 4 | 22 |
| R10 | Plant protein subcellular localisation with small PLMs, homology-aware | many (DeepLoc 2.0 covers plants) | UniProt | 3 | 2 | 2 | 5 | 3 | 4 | 2 | 3 | 24 |
| R11 | Plant antimicrobial peptides predictors under homology control | AMP benchmarks (2026 AMPBench-MT, not plant) | APD3, PhytAMP | 3 | 3 | 3 | 3 | 4 | 4 | 3 | 3 | 26 |
| R12 | Effector-triggered immunity: predicting NLR integrated-domain (ID) classes from sequence | NLRtracker, Resistify (2025) | RefSeq NLR atlases (Zenodo) | 3 | 3 | 3 | 4 | 3 | 3 | 3 | 4 | 26 |
| R13 | Grain NIRS composition models across instruments/seasons | chemometrics literature | few public plant sets | 3 | 3 | 3 | 2 | 5 | 4 | 3 | 3 | 26 |
| R14 | Plant disease-severity image regression with field shift | crowded | PlantVillage etc. | 3 | 2 | 2 | 3 | 2 | 3 | 2 | 4 | 21 |
| R15 | Herbarium phenology from digitised specimens | several | iDigBio/GBIF | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 23 |

## E.3 Kill test (top 3)
### R1 — R-protein predictors under homology/domain control
- Only known parts? The parts (identity-thresholded splits, Pfam baselines, PLM embeddings) are known; the contribution is a measured answer to a plant-biology question that published tools claim to solve: whether predicted "R-protein-ness" reflects immune function or merely shared domain architecture/homology, tested with (i) identity-stratified and clade-held-out splits, (ii) domain-matched non-immune negatives (developmental LRR-RLKs/RLPs, non-immune kinases), (iii) an external, experimentally validated set (RefPlantNLR) and post-training-date clones. PASS.
- Simpler method gets the same result? That is one of the hypotheses (BLAST/Pfam rule baselines); if they match, that is the finding, with a protocol others can reuse. PASS.
- Gap real? PRGminer (FPS 2025) reports 98.75% accuracy from dipeptide composition with k-fold CV; PlantDRPpred alone controls identity (<=40%). No study tests domain-matched negatives or immune-vs-developmental receptor discrimination. PASS.
- Data too small/leaky? Positives: ~150 PRGdb reference R proteins + 415 RefPlantNLR + Swiss-Prot defense-annotated; leakage is the object of study and is controlled by clustering (MMseqs2/CD-HIT-like identity clusters computed in-house). PASS.
- Survives statistics? Many proteins; repeated cluster-level splits; bootstrap CIs over clusters; paired tests. PASS.
- Generalises beyond one dataset? 3 published training sets + external RefPlantNLR + temporal external. PASS.
- Research or engineering? Research question about what sequence classifiers learn about plant immunity. PASS.
- Depth? Yes.
VERDICT: PASS.
### R2 — phenomic calibration transfer
- Data too small: only two open spectral datasets (wheat ~2 environments, poplar 2 sites); no external dataset; G7/G8 minimum (external dataset) cannot be met. FAIL (data).
### R8 — ML vs process gas-exchange models
- Data access unverified (figshare/GitHub mirrors; github blocked); differentiable PIML photosynthesis (JGR-B 2025) already targets generalisability. FAIL (prior art + access risk).
Selected: R1. Sibling check 2026-11-29T22:50Z: no sibling topic involves protein classification or plant immunity receptors (f_1 rejected a related idea, C7, in its own list; f_1 has priority only if it later chooses it — recheck before freeze).
