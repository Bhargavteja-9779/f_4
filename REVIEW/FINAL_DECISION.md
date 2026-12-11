# K.7 Final Decision

## READY FOR SUBMISSION (pending human-only front-matter blockers)

All autonomous exit gates are satisfied:

- **Novelty upgrade (E5)** — after the first exit, a new causal domain-ablation
  experiment (E5, pre-registered as amendment A9 before running) was added, turning
  the central claim from correlational to causal: the kinase domain is causally
  necessary for the released model's receptor-kinase R calls (delete/shuffle flip
  ~29–30% vs 0% length-matched control, McNemar p<0.001, n=41, secondary arm),
  while the defining NB-ARC domain is NOT necessary for NLR calls (~0% flips, the
  pre-registered primary arm — reported honestly as not supported). Figure 7 added.
- **J.5 exit condition (re-earned on the E5 manuscript)** — two consecutive
  MINOR-only cycles: R21 (independent subagent, REVIEW/review_R21.md) and R22
  (inline after its subagent hit the usage limit, REVIEW/review_R22.md). The E5
  integration was independently reviewed in R18 (2 MODERATE, fixed) and the full
  manuscript in R19 and R20 (each one MODERATE + MINOR, fixed); R21/R22 are the two
  clean cycles. 0 FATAL/MAJOR throughout. (The earlier pre-E5 exit rested on R16/R17.)
- **E.6 benchmark gate** — passed (benchmark_score 41, gate passed).
- **K.1 consistency audit** — REVIEW/final_audit.md: every manuscript number
  traces to a committed results file; check_numbers PASS (44 numbers, 0
  untraceable); no section-to-section numeric drift.
- **K.2 reproducibility** — run_all.py regenerates all results/tables/figures
  from checksummed public inputs; render 109/109, style_lint PASS this session.
- **K.3 final manuscript** — Final_Manuscript.docx (5,313 main-text words) and
  Final_Manuscript.pdf (457 KB) built and inspected; all required Frontiers
  sections, Data Availability, Ethics, CRediT, Funding, Conflict of Interest
  and an accurate Generative AI statement present.
- **K.4 cover letter** — cover_letter.docx built; accurate real numbers, scope
  fit, originality/non-simultaneous-submission statement, no exaggeration.
- **K.5 manifest / package** — submission/Target_Journal_Submission.zip +
  MANIFEST.md.
- **K.6 rejection-risk** — REVIEW/rejection_risk.md: no FATAL/MAJOR open;
  residual risks Medium (reviewer taste on framing/scope) and Low, all disclosed.

## This is NOT a claim of guaranteed acceptance.
Residual reviewer-taste risk on the reframing and on ESM2 model-capacity scope
remains and cannot be eliminated autonomously.

## HUMAN BLOCKERS — must be filled by the authors before actual submission
1. Author names, affiliations, corresponding-author email.
2. Repository URL + Zenodo DOI (Data Availability Statement).
3. Funding statement.
4. PRGdb reuse-licence confirmation (data/DATASETS.md).
5. Cover-letter date + three suggested reviewers (no conflicts).

The manuscript and package are complete and internally consistent; only these
human-supplied inputs stand between the package and submission.

---

## Update — 2026-12-11: J.5 exit RE-EARNED on the A10 + A11 manuscript

After the E5 exit the manuscript was strengthened twice more and re-reviewed to a
fresh pair of clean cycles:

- **A10 (LRR / region ablation)** — pre-registered before running (git-verified);
  places the released model's NLR R call in a distributed C-terminal region
  (post-NB-ARC shuffle flips ~28%, joint NB-ARC+post ~37%, so ~63% survive), with
  the Pfam-LRR fragments and the LRR-RLK/RLP ectodomain not necessary (0%). Figure 8.
- **A11 (locked-test sensitivity)** — pre-registered before computing (A11 commit
  b34bb38 precedes script 65e6bd5 and results 10aeea9). Excluding all 2,008
  first-version locked proteins leaves both primary results essentially unchanged
  (decision rule H6 met). Supplementary Table S6.
- **Retitle** — to the mechanism-level claim supported by every method tested:
  "Resistance-protein predictors flag receptor architecture, not immune function".
- **Review loop R23–R31** — R25 found a MAJOR (audit over-claim) and R26–R29 each a
  MODERATE (audit wording/coding; v1-locked re-use → A11; homology framing; title
  scope), all fixed and routed through machine-generated files. **R30 and R31
  (independent subagents) are both MINOR-only** — the two consecutive clean cycles
  required by J.5. Gates PASS (check_numbers, style_lint, verify_state); every
  number traces to a committed results file.

The submission package (submission/Target_Journal_Submission.zip, rebuilt via
scripts/build_submission.py) now includes Figure 8, Supplementary Table S6, the
A11 analysis and prereg, the retitled manuscript/cover letter, and reviews through
R31. The HUMAN BLOCKERS below are unchanged and remain the only items outstanding.
