# HANDOFF (updated 2026-11-29 ~23:20Z)
## Done
- C.1; D.1-D.6: journal = Frontiers in Plant Science (Q1, JIF 5.9; median sub->acc 50 d, n=60). journal_selection/.
- Round-1 topic C1 (conformal GP) ABANDONED: overlap with siblings f_1 (conformal selection, EasyGeSe) and f_3 (environment conformal, SoyNAM/G2F). See STATE/NEGATIVE_RESULTS.md, literature/abandoned_C1/.
- Round-2 topic R1 selected (literature/candidates.md): homology- and domain-controlled re-evaluation of plant R-protein predictors; audit of the published PRGminer models (GPL-3 TFLite models in its GitHub repo, cloneable via git) + retrained replicas + BLAST/Pfam/PLM baselines.
- Data so far: data/raw/uniprot/sprot_viridiplantae.tsv.gz (UniProt 2026_04, 42,110 reviewed plant proteins), QuickGO experimental GO (defense GO:0098542/GO:0006952, development GO:0032502).
- Tools installed by apt/pip (must be reinstalled each session; add to setup_env.sh): mmseqs2, hmmer, ncbi-blast+, torch (CPU), transformers, ai-edge-litert, biopython, pyreadr, sklearn.
## Running
- Background subagent building benchmark/reference_set.csv + rubric_scores.csv for FPS sequence-predictor papers (old C1 files moved to benchmark/abandoned_C1/).
- Timeline sample for Sec. Plant Pathogen Interactions (journal_selection/timeline_samples/front_plant_sci__plant_pathogen_interactions.csv).
## Next three actions
1. scripts/build_benchmark_sets.py: RefPlantNLR AA (Zenodo 3936022), Swiss-Prot receptor-architecture classes, immune (exp GO) vs developmental-only receptors, generic negatives, Arabidopsis proteome UP000006548; Pfam (hmmscan) annotations; MMseqs2 identity clusters.
2. experiments/PREREGISTRATION.md BEFORE running any model on evaluation sets; commit; mirror tag prereg-v1.
3. Literature matrix round 2 (literature/matrix.csv) + novelty map + benchmark gate on planned study.
## Known problems
- git tag push refused (403) -> milestones in STATE/milestones.md.
- github.com web/API 403; `git clone https://github.com/<public repo>` works via proxy.
## HUMAN BLOCKERS
- none
