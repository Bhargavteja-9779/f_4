# HANDOFF (updated 2026-11-30, after review batch 1)
## Where we are
- manuscript-v1 (R1 topic: plant R-protein predictor re-evaluation, Frontiers in Plant Science) went through reviews R00-R04 (REVIEW/review_R0*.md; merged issues REVIEW/issues.csv: 3 FATAL, 22 MAJOR, 28 MODERATE, 22 MINOR).
- Robust finding (all reviewers agree): released PRGminer calls 67/68 developmental receptors R (12/13 clusters 100%); generic negatives make the task solvable by architecture/length.
- NOT robust (must be fixed/reframed): (1) pooled out-of-fold AUROC across fold models inflates/deflates cluster-CV tier AUROCs (R04-1) -> compute per fold; (2) labels: NOT qualifiers ignored, IEP used, dual-function receptors in positives, GO:0006952 unused, ZAR1/TMM errors (R01); (3) RQ4 pre-registered locked rule was met by ESM2-35M/BLAST (5 clusters) -> must be reported; (4) E3 underpowered (15 clusters) -> permutation null + MDE; (5) newer tools DREM (weights not public), R-Predictor, PRGdb 5.0 (462 refs downloaded to data/raw/prgdb/PRGdb5_ReferenceResistanceGenes.fasta.gz).
## v2 status (2026-11-30)
- Amendments A1-A3 in experiments/PREREGISTRATION.md (labels v2, no locked partition in v2, per-fold AUROC, nested 4-config tuning, DPC-CNN dropped, E3 permutation null, external = new PRGdb5 refs <40% id: 23 proteins; 85 at <90%).
- Benchmark v2 built (src/rprot/build_sets.py; v1 copy in data/processed/v1/): P 471 (RefPlantNLR 415 + P_imm_exp 101 minus dups), N_dev 69, D_dual 17, N_gen 9567; matched LRR-RLK/RLP subset 26 immune vs 59 dev in 11 clusters.
- Done: E1 v2 (results/runs_v2/E1; N_dev 68/69 called, D_dual 17/17), E4 v2 (results/runs_v2/E4; cytoplasmic kinases 476/511 called; other 674/27640), E2 v2 for pfam_rule, length_lr, blast_nn, esm8m_lr, esm35m_lr (results/runs_v2/E2), E3 v2 for length_lr, esm8m_lr, esm35m_lr (results/runs_v2/E3; ESM2-35M cluster30 0.779, null q95 0.79, p=0.048 uncorrected).
- Running (background, restart with DONE-marker resume if killed): `PYTHONPATH=src python3 -m rprot.e2v2 rf_aacdpc svm_cksaap` and `PYTHONPATH=src python3 -m rprot.e3v2 rf_aacdpc svm_cksaap`; then `python3 -m rprot.e3v2 blast_nn`.
## Next actions
1. After runs: `python3 scripts/compute_statistics_v2.py`; external release (new script: score PRGminer + refit each method on all labelled data, score PRGdb5 new refs; log access); update make_tables/make_figures to statistics_v2.json.
2. Rewrite manuscript_src.md (placeholders -> statistics_v2.json; render_manuscript must read statistics_v2.json): reframed title/abstract; per REVIEW/revision_plan_R1.md items 13-17 and 18-25; write REVIEW/response_R00..R04.md; verifier subagent closes issues.
3. Review batch 2 (R05-R13) with fresh subagents; benchmark gate v2.

## Session 2 status (2026-12-02)
- Environment: new personal cloud environment "f_4" (allows UniProt/EBI/Zenodo/PRGdb/HuggingFace/Crossref). download-r2.pytorch.org still blocked -> torch installed from PyPI (`pip install torch==2.15.0`).
- E3 A6 rerun was incomplete (feb538b deleted results.json; only length_lr finished). Running now (DONE = results.json; rerun skips finished methods):
  `PYTHONPATH=src python3 -c 'from rprot import blast_prep; blast_prep.v2_allvsall()' && PYTHONPATH=src python3 -m rprot.e3v2 blast_nn`
  `PYTHONPATH=src python3 -m rprot.e3v2 rf_aacdpc svm_cksaap`; then `python3 -m rprot.e3v2 esm8m_lr esm35m_lr`.
- Then: `python3 scripts/compute_statistics_v2.py`; `python3 scripts/render_manuscript.py` (manuscript.md was stale: 14 E3 jackknife keys missing); make_tables/figures; build_docx.
- issues.csv now includes R05/R11/R12 issues (status open, verifier pending). R11-1 FATAL (novelty: robust findings not novel, novel finding not robust) requires an E.6.5 novelty iteration before further review cycles.
## HUMAN BLOCKERS
- none
