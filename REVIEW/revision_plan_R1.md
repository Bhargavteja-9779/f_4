# Revision plan after review batch 1 (R00-R04) — written 2026-11-30, before any re-run
## A. Benchmark v2 (label corrections; R01-1..5, R00-5, R03-9)
1. QuickGO: drop annotations with a NOT qualifier; drop ECO:0000270 (expression pattern, IEP); immune evidence = experimental GO:0006952 (defense response) descendants excluding wound/abiotic-only terms; developmental evidence as before.
2. Dual-function receptors (experimental immune AND developmental evidence, or any defence annotation for N_dev) form a separate class "D_dual" excluded from P and N_dev; reported descriptively (PRGminer calls).
3. Architecture: union of Swiss-Prot Pfam cross-references and hmmsearch hits; transmembrane from UniProt curated "Transmembrane" keyword where available (heuristic only for RefPlantNLR); all RefPlantNLR entries classed NLR; new class "cytoplasmic kinase" (kinase without ectodomain/TM) for the proteome analysis.
4. Exact identities rebuilt; locked-test clusters re-derived with the same procedure and seed (proteins in previously locked clusters stay locked where clusters persist) — locked membership is assigned by protein: any protein locked in v1 stays locked; new proteins inherit by cluster.
## B. Analyses
5. Subclass-matched immune vs developmental contrast restricted to LRR-RLK and LRR-RLP (classes with both labels), reported with cluster-bootstrap CIs; pre-specified as primary for RQ4 in amendment.
6. E3 with calibrated null: label-permutation within architecture subclass (1,000 refits for fast methods), report observed AUROC vs null; minimum detectable effect from simulation (R03-2).
7. E3 under two protocols: cluster-disjoint (30%) and random CV, to show the dependence on ectodomain-family transfer (R01).
8. Pre-registered secondary analyses now reported: 40/60/90% identity sensitivity for E2 (fast methods), MCC/AUPRC, Brier/ECE, Newcombe CIs, paired method comparisons, E3 Holm family, RQ5 implied precision (R03-5).
9. Uncertainty: primary intervals = cluster bootstrap; seed SDs shown only as optimisation variability; paired cluster-bootstrap for protocol effects (replace Wilcoxon-over-seeds as primary) (R03-3).
10. Nested tuning for fast methods (inner tuning within outer folds) as a sensitivity analysis (R03-7).
11. External set: PRGdb 5.0 reference (462) filtered <90% and <40% identity to benchmark (R02-7, R00-19).
12. Second released tool: DREM weights not public (request in checklist); PlantDRPpred released model — attempt (R02-5).
## C. Manuscript
13. Title/abstract reframed: robust, pre-registered finding = published tool and composition models treat receptor architecture as R evidence; immune-vs-developmental separation is undecidable with current labelled data (minimum detectable AUROC), not "absent". State the RQ4 rule and its locked-test outcome explicitly (R00-1, R03-1, R03-4).
14. PRGminer framed fairly: its label space is receptor architecture by design; users may read it as resistance function (R00-4, R01).
15. Cite DREM, PRGdb 5.0, R-Predictor, WheatRPred, RGA concept (Sekhwal 2015; RGAugury; DRAGO 2), Kourelis & van der Hoorn 2018, Paul 2026 / Sidorczuk 2022 protocol precedents (R02).
16. Fix Brabham citation claim; numbers consistency (98.5%); AI disclosure in Methods with model id; Figure 1 legibility, RGB TIFFs, widths; table labels; reference formatting; remove internal paths; supplementary audit file of the 16-article FPS review (R00).
17. Results/Discussion claims matched to evidence (R00-7, R03-8).
These changes and the second release access are recorded as a dated amendment in experiments/PREREGISTRATION.md before running.
