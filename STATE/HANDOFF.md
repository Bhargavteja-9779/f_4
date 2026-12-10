# HANDOFF (updated 2026-12-10)
## Where we are: NOVELTY UPGRADE (E5) added; J.5 RE-EARNED (R21+R22 MINOR-only); packaging refreshed
- NOVELTY upgrade: added E5 causal domain-ablation (prereg amendment A9, committed
  before running; Figure 7). Finding: kinase domain causally necessary for RLK R
  calls (del/shuffle flip ~29-30% vs 0% length-matched control, McNemar p<0.001,
  n=41, SECONDARY arm); NB-ARC NOT necessary for NLR calls (~0% flips, PRIMARY arm,
  reported honestly as not supported). src/rprot/e5_ablation.py, results/e5_ablation.json.
- Review history: pre-E5 exit on R16/R17. E5 integration independently reviewed in
  R18 (2 MODERATE fixed), full manuscript R19 (MINOR+blocker) and R20 (1 MODERATE
  fixed). J.5 RE-EARNED by R21 (independent, MINOR-only) + R22 (inline, MINOR-only).
- 0 FATAL/MAJOR/MODERATE open (excl. human blockers). Residual MINORs: disclosed
  Youden-J optimism (Table S5) and front-matter HUMAN BLOCKERs (below).
- Mechanical gates PASS: render 127/127, check_numbers PASS (44 numbers, 0
  untraceable), style_lint PASS; abstract 350/350; main text ~6,160 words; PDF ~0.5 MB.
- NEXT: finalize Part K deliverables (cover letter, AI-use disclosure,
  supplementary bundle, submission zip), then STATE -> done pending HUMAN BLOCKERs.

## (prior) review cycle 2 on v2 manuscript — R10/R15 fixes applied
- Manuscript v2. Robust finding: predictors (incl. released PRGminer, 68/69 developmental receptors called R) flag receptor/kinase ARCHITECTURE, not immune function; architecture-rule + length match learned methods vs generic. Within LRR receptors NO method robustly separates immune vs developmental after multiple-testing correction: BLAST homology (0.845) rests on ONE dominant 48/85 cluster and collapses to 0.609 on the retrained leave-one-cluster-out jackknife; ESM2-35M exceeds its null only nominally at seed-0 (p 0.042, Holm 0.21). External PRGdb5 <40%: BLAST 0%, ESM2-35M 96%.
- E3 COMPLETE: all 6 methods have results.json (rf/svm 200 perms, rest 2,000) with the correct RETRAIN leave-one-cluster-out jackknife (scripts/e3_jackknife_retrain.py); score-level bootstrap removed.
- Reviews done: cycle1 R00-R04; cycle2 R05, R11, R12, and R10 (associate editor: MAJOR REVISION, 2 MAJOR + 4 MODERATE + 3 MINOR — ALL actionable items fixed, see REVIEW/response_R10.md).
- Pipeline regenerated and GREEN: render 107/107, CHECK_NUMBERS PASS (39 traceable), STYLE_LINT PASS, tables/figures/DOCX (4,972 words)/PDF (453 KB) rebuilt.
## NEXT
1. Complete cycle-2 reviews still outstanding: R14 statistician and R07 competitor (subagents died on the 5-hour limit; do inline or re-spawn). Fix any MAJOR/MODERATE; re-verify.
2. J.5 exit check: need TWO consecutive full review cycles with MINOR-only issues. R10 cycle had MAJOR issues (now fixed) so it does NOT count as a clean cycle; need at least two more clean passes.
3. Final package (K): cover letter, AI-use disclosure, supplementary, zip.
## ENV REBUILD (if wiped): bash scripts/setup_env.sh; python scripts/get_data_rprot.py (now includes PRGdb5 ref set, checksummed); PYTHONPATH=src python -m rprot.build_sets && python -m rprot.splits; python scripts/compute_embeddings.py; PYTHONPATH=src python -c "from rprot import blast_prep; blast_prep.v2_allvsall()". Currently INTACT.
## HUMAN BLOCKERS (for final submission only; do not block analysis):
- Author names, affiliations, corresponding-author email (AUTHOR_* / AFFILIATION_PLACEHOLDER / CORRESPONDING_AUTHOR_PLACEHOLDER).
- Repository URL + Zenodo DOI for the deposited code/data (REPOSITORY_URL_PLACEHOLDER / DOI_PLACEHOLDER).
- Funding statement.
- PRGdb reuse licence: not explicitly posted by prgdb.org; confirm terms (sequences are literature-curated from public NCBI/UniProt records). DATASETS.md flags this.
