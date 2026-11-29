# HANDOFF (updated 2026-11-30)
## Done
- Journal: Frontiers in Plant Science (journal_selection/). Topic R1 (literature/candidates.md): re-evaluation of plant R-protein predictors (topic-frozen; C1 abandoned for sibling overlap).
- Pre-registration experiments/PREREGISTRATION.md (+ dated deviations). Benchmark data/processed/rprot_*; locked test data/splits/locked_test_clusters.txt.
- E1 dev: released PRGminer calls 57/57 developmental receptors R (N_gen 3.9%).
- E2 dev (10 seeds x random/cluster30) DONE for pfam_rule, length_lr, rf_aacdpc, svm_cksaap, esm8m_lr, blast_nn. E3 dev DONE for length_lr, rf, svm, esm8m, blast.
- Key dev findings: P vs N_gen AUROC ~0.99-1.0 everywhere (Pfam rule = 1 by construction; length alone 0.96). SVM-CKSAAP vs N_dev: 0.66 random -> 0.52 cluster. Architecture-matched immune vs developmental receptors: all models <=0.51 (E2 decomposition) and E3 best = length 0.67 / BLAST 0.66, ESM8m 0.50.
- REVIEW/real_reviewer_patterns.md (30 real reviews). benchmark gate v1 passed (planned).
## Running / pending
- scripts/compute_embeddings.py (ESM2-35M) -> data/interim/features/esm35m.npz (NOT in git; recompute ~40 min).
- Then: `PYTHONPATH=src python3 -m rprot.e2_cv esm35m_lr dpccnn`; `PYTHONPATH=src python3 -m rprot.e3 esm35m_lr`.
## Next three actions
1. Finish esm35m + dpccnn (dpccnn est. 2-4 h CPU; if too slow record deviation: 5 seeds).
2. `python run_all.py --mode full --release --reason "pre-registered release after all development runs"` (logs access).
3. scripts/make_tables.py / make_figures.py / results/statistics.json (cluster bootstrap, Holm), then manuscript (Part H/I) and review rounds (Part J).
## Known problems
- Tag push 403 -> STATE/milestones.md. github.com web 403; git clone works.
- Tools must be reinstalled each session: bash scripts/setup_env.sh; data: python scripts/get_data_rprot.py; PYTHONPATH=src python -m rprot.build_sets (deterministic; outputs committed).
## HUMAN BLOCKERS
- none
