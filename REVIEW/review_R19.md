# Independent Review R19 — full-manuscript adversarial pass (post-E5)

**Provenance:** Independent general-purpose subagent reviewer, full rendered
manuscript, cross-checked against committed results JSON. Completed successfully.

## Verdict: no FATAL, no MAJOR.

Reviewer-confirmed PASS:
- Numeric consistency: check_numbers PASS (42 numbers); ~20 values spot-checked
  across E1–E5, external and secondary metrics all reconcile to the JSON files.
  RLK n=41 independently re-derived (11 LRR-RLK + 22 Lectin-RLK + 4 LysM-RLK +
  4 other-ectodomain-RLK from E1 P-by-arch).
- E5 coherence: no contradiction with E1–E4; n=41 caveat present at every kinase
  claim; negatives (E3 ESM2-35M nominal-only; E5-NLR primary not supported)
  stated without spin.
- Logic: figures 1–7 and Tables 1–5 + S1–S5 all present; 58 citations resolve;
  no leftover placeholder tokens in the rendered manuscript.
- Statistics: permutation nulls, Holm, Wilson CIs, McNemar all correctly used
  and described; anti-conservative-tuning caveat disclosed.

## Findings and resolution

- **MODERATE (HUMAN BLOCKER, not autonomously fixable) — Data Availability
  repository URL and Zenodo DOI unresolved.** Reviewers cannot fetch the code/data
  to verify reproducibility until the authors deposit it. This is a pre-identified
  submission-time HUMAN BLOCKER (listed in HANDOFF.md and FINAL_DECISION.md), not a
  defect in the analysis or manuscript content. NO autonomous fix possible; it is
  disclosed as a blocker. Does not reset the MINOR-only review clock, which the
  J.5 framework separates from human blockers.

- **MINOR — abstract did not state the E5 primary/secondary asymmetry.** → FIXED:
  abstract now reads "the pre-registered secondary arm, n = 41" for kinases and
  "the primary NLR set" for NB-ARC.

- **MINOR — Results "(NLR, RLK or RLP)" for the 729 receptor proteins silently
  omitted TIR-only and LysM-RLP.** → FIXED: changed to "(NLR, RLK, RLP or
  TIR-only)", matching the architecture rule defined in Methods.

- **MINOR — Generative-AI statement nested in Acknowledgments** rather than its
  own header. NOT changed: Frontiers policy explicitly permits the generative-AI
  disclosure within the Acknowledgments section; the statement is complete and
  accurate (tool, models, use, author verification). Acceptable as-is.

- **MINOR — "external evaluated once"** is slightly generous (a v1 release access
  plus the v2 PRGdb5 access exist in the access log). NOT changed: the Revisions
  narrative and amendment A2 already disclose the v1-vs-v2 access structure
  explicitly; the claim refers to the single v2 external access.

## Classification of this cycle
Only MINOR findings were autonomously actionable (all fixed); the single MODERATE
is a disclosed HUMAN BLOCKER (repo/DOI) outside autonomous scope. This counts as a
MINOR-only cycle (modulo human blockers) — the FIRST of the two consecutive clean
cycles required to re-earn the J.5 exit after the E5 addition. R20 to follow.

Gates after fixes: render 125/125, check_numbers PASS, style_lint PASS; abstract
350/350; main text 5,917; DOCX/PDF rebuilt.
