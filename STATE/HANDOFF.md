# HANDOFF (updated 2026-11-30, after review batch 1)
## Where we are
- manuscript-v1 (R1 topic: plant R-protein predictor re-evaluation, Frontiers in Plant Science) went through reviews R00-R04 (REVIEW/review_R0*.md; merged issues REVIEW/issues.csv: 3 FATAL, 22 MAJOR, 28 MODERATE, 22 MINOR).
- Robust finding (all reviewers agree): released PRGminer calls 67/68 developmental receptors R (12/13 clusters 100%); generic negatives make the task solvable by architecture/length.
- NOT robust (must be fixed/reframed): (1) pooled out-of-fold AUROC across fold models inflates/deflates cluster-CV tier AUROCs (R04-1) -> compute per fold; (2) labels: NOT qualifiers ignored, IEP used, dual-function receptors in positives, GO:0006952 unused, ZAR1/TMM errors (R01); (3) RQ4 pre-registered locked rule was met by ESM2-35M/BLAST (5 clusters) -> must be reported; (4) E3 underpowered (15 clusters) -> permutation null + MDE; (5) newer tools DREM (weights not public), R-Predictor, PRGdb 5.0 (462 refs downloaded to data/raw/prgdb/PRGdb5_ReferenceResistanceGenes.fasta.gz).
## Next actions (REVIEW/revision_plan_R1.md is the authoritative list, items 1-25)
1. Amend experiments/PREREGISTRATION.md (dated) with v2 labels, per-fold AUROC, nested tuning, E3 null, second release access.
2. Implement benchmark v2 (src/rprot/build_sets.py + new src/rprot/splits.py), per-fold metrics (e2_cv.py, compute_statistics.py), nested tuning, E3 null, PRGdb5 external; extend run_all.py to everything.
3. Rerun dev (E1-E3), then a second logged release; regenerate stats/tables/figures; rewrite manuscript (reframe title/abstract); write REVIEW/response_R00-R04.md; verifier subagent closes issues; then review batch 2 (R05-R13).
## HUMAN BLOCKERS
- none (DREM weights only by request: listed in manuscript/AUTHOR_VERIFICATION_CHECKLIST.md as optional).
