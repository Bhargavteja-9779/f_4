# HANDOFF (updated 2026-12-01, session 2)
## Where we are
- v2 manuscript under review cycle 2 (batch 2). Done in batch 2: R05 (data), R11 (final rejector: R11-1 FATAL thin contribution), R12 (integrity); verifier adjudicated batch 1 (REVIEW/verification_cycle1.md).
- Session 2: environment "f_4" (personal cloud env) created with UniProt/EBI/PRGdb/HF hosts. Raw data re-downloaded (scripts/get_data_rprot.py; Pfam still downloading if not present).
- Response to R11-1: label expansion checked and infeasible (DECISIONS 2026-12-01); amendment A7 = honest 12-test E3 family + drop-dominant-cluster criterion, and new E5 (src/rprot/e5.py): PRGminer on 6 reference proteomes, nearest characterised homolog class of every call.
- E5 arabidopsis done (results/runs_v2/E5/arabidopsis): 1718 calls; 53% non-NLR receptor/kinase; among calls with a characterised homolog at >=40% id, 30% (26-34%) developmental-only.
## Running / to (re)start if killed (all skip finished work)
1. `PYTHONPATH=src python -m rprot.e3v2 esm8m_lr esm35m_lr svm_cksaap` (2000 perms; ~1h each)
2. `PYTHONPATH=src python -m rprot.e5 rice tomato potato maize soybean`
3. `PYTHONPATH=src python -c "from rprot import blast_prep; blast_prep.v2_allvsall()"` then `python -m rprot.e3v2 blast_nn rf_aacdpc` (rf ~3h)
## Next
- compute_statistics_v2.py: E3 Holm over 12 tests + A7 criterion; E5 block; tables/figures; manuscript (E5 Results subsection, R11-4/R12-1 external text fix, R11-3 permutation count); verifier; reviews R07, R10, R02b, R03b.
## HUMAN BLOCKERS
- none (R00-2 author/affiliation placeholders are for the human authors at submission)
