# HANDOFF (updated 2026-12-09)
## Where we are: review cycle 2 on v2 manuscript
- Manuscript v2 fully reframed after cycle-1 + cycle-2 reviews. Robust finding: predictors (incl. released PRGminer, 68/69 developmental receptors called R) flag receptor/kinase ARCHITECTURE, not immune function; architecture-rule + length match learned methods vs generic. Within LRR receptors NO method robustly separates immune vs developmental: the one nominal signal (BLAST homology) rests on ONE dominant cluster (collapses on drop) and fails to generalise (external PRGdb5 <40%: BLAST 0%, ESM2 ~95%).
- Reviews done: cycle1 R00-R04 (fixed->v2); cycle2 R11 (rejector), R12 (integrity, no FATAL), R05 (data; found dominant-cluster issue -> reframed), verifier (32 closed/36 partial/5 open/2 obsolete, REVIEW/issues.csv).
## RUNNING NOW
- E3 rerun (2000 perms + leave-one-cluster-out jackknife + cluster bootstrap): `PYTHONPATH=src python3 -m rprot.e3v2 esm35m_lr rf_aacdpc svm_cksaap blast_nn` (length,esm8m already have results.json). Log /tmp/claude-0/e3c.log.
## NEXT after E3 finishes
1. `python3 scripts/compute_statistics_v2.py` (~1 min); `python3 scripts/render_manuscript.py` (renders manuscript.md + cover_letter_rendered.md); `python3 scripts/check_numbers.py`; `python3 scripts/style_lint.py`; `python3 scripts/make_tables.py`; `python3 scripts/make_figures.py`; `python3 scripts/build_docx.py`; soffice pdf.
2. Launch remaining cycle-2 reviewers (fresh subagents): R14 statistician, R07 competitor, R10 associate editor (brief REVIEW/reviewer_brief_v2.md). Then fix, re-verify, check J.5 exit.
## ENV REBUILD (if wiped): bash scripts/setup_env.sh; python scripts/get_data_rprot.py; PYTHONPATH=src python -m rprot.build_sets && python -m rprot.splits; python scripts/compute_embeddings.py; PYTHONPATH=src python -c "from rprot import blast_prep; blast_prep.v2_allvsall()". Currently INTACT (tools, embeddings, blast table, raw data all present).
## HUMAN BLOCKERS: none (author/affiliation/DOI placeholders are for humans; AUTHOR_VERIFICATION_CHECKLIST.md).
