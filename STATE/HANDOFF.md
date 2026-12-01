# HANDOFF (updated 2026-12-01, session 2 — runs killed on user request, account switch)
## Environment (new session)
- Use cloud environment **f_4** (personal; allows UniProt, EBI, PRGdb, Hugging Face + CDN hosts). Default env blocks these.
- Setup: `pip install -r requirements.txt` (torch from PyPI works); `python scripts/get_data_rprot.py` (all checksums OK incl. PRGdb5, Pfam);
  `git clone https://github.com/usubioinfo/PRGminer external/PRGminer && git -C external/PRGminer checkout 15322bf`;
  BLAST all-vs-all: `PYTHONPATH=src python -c "from rprot import blast_prep; blast_prep.v2_allvsall()"` (~15 min).
  ESM2 needs HF_HUB_DISABLE_XET=1 (set in features.py); revisions pinned.
## Done this session
- C.0 resume; v2 fold test fixed; amendments A7 (12-test E3 Holm + drop-dominant criterion; E5) and A8 (refit-without-dominant-cluster sensitivity).
- R11-1 response: label expansion infeasible (DECISIONS 2026-12-01) -> E5 crop-proteome consequence (src/rprot/e5.py).
- E5 done: arabidopsis, rice, tomato. ~24-30% of PRGminer calls with a characterised homolog (>=40% id) are nearest a developmental receptor; NLR rule 0; PRGminer score AUROC imm- vs dev-nearest ~0.52-0.54.
- E3 A6 (2000 perms) done: blast_nn (0.845, p=1/2001, drop_dominant 0.776 > q95 0.728 -> meets A7), length_lr. S-A8 done: blast_nn (cluster30 0.616, p 0.26; random 0.80), length_lr.
- R11-9 audit: 0/69 N_dev in PRGdb4/5 refs at >=90% id (results/audit/ndev_in_prgdb.json).
- Manuscript src: Methods (perm counts, Holm family, SVM subsample, E5), E3 Results/Discussion rewritten (signal within one family), new E5 Results subsection, external CIs, PRGdb audit, references fixed. Abstract and title NOT yet updated for E5/E3.
- issues.csv rebuilt in prescribed schema (scripts/merge_issues.py).
## Killed (restart; all resume)
1. `PYTHONPATH=src python -m rprot.e3v2 esm8m_lr esm35m_lr svm_cksaap rf_aacdpc` (~1-3 h each; rf slowest)
2. `E3_DROP_DOMINANT=1 PYTHONPATH=src python -m rprot.e3v2 esm8m_lr esm35m_lr svm_cksaap rf_aacdpc`
3. `PYTHONPATH=src python -m rprot.e5 potato maize soybean`
## Next
- `python scripts/compute_statistics_v2.py && python scripts/make_tables.py && python scripts/make_figures.py && python scripts/render_manuscript.py && python scripts/check_numbers.py && python scripts/style_lint.py`
- Rewrite abstract + title (H.2 re-score) with E5 and S-A8; add Fig 7/Table 6 legends; rebuild docx; verifier subagent on R05/R11/R12 issues; reviews R07, R10, R02b, R03b (brief: REVIEW/reviewer_brief_v2.md, update key claims); benchmark gate re-run.
## HUMAN BLOCKERS
- none (author placeholders and PRGdb reuse terms to be confirmed by humans before submission)
