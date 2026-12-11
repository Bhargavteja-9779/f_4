# Review R28 — independent adversarial full-manuscript pass (A10 manuscript)

**Provenance:** Independent reviewer subagent (fresh context), task id
`ae89247ffe1aad9bd`, 2026-12-11. Ran both gates and hand-re-derived every headline
number from the JSON/CSV. Confirmed all R25/R26/R27 fixes landed and reconcile
exactly with the committed results files; verified the recently-touched audit
paragraph has no remaining internal inconsistency (maize row now consistent).

Found **two MODERATE** issues plus three MINORs. Both MODERATEs are disclosed
design properties rather than errors; the actionable one (v1 locked-test re-use)
was addressed with a pre-registered sensitivity analysis, and the other with a
tightened framing sentence. All three MINORs fixed. Streak stays at 0.

## Automated gates (reviewer re-ran)
- `check_numbers.py`: **PASS** (typed numbers 43; not-traceable empty).
- `style_lint.py`: **PASS** ("significant" 0; 210 sentences, mean 34.9, SD 20.8).

Reviewer independently reproduced all headline numbers (E1–E5, proteome split
705/476/674/1,855, external bins, Table 3/4/5, locked S3), confirmed figs 1–8,
Tables 1–5, Supp S1–S5 present, and found no over-claim, no untraceable number,
no statistical error beyond the p-rounding nit, and causal language correctly
restricted to the secondary RLK arm.

## Findings and fixes

### MODERATE 1 — re-use of v1 locked-test proteins in v2 CV (ADDRESSED with pre-registered sensitivity analysis A11)
The v1 locked-test proteins re-enter the v2 CV pool; amendment A2 argues they were
seen in v1 only through aggregate metrics, never at the protein level in any v2
modelling decision. A hard reviewer would ask for an explicit sensitivity check.
**Action:** pre-registered amendment **A11** (committed BEFORE computing, git
`b34bb38`) and ran `scripts/locked_sensitivity.py`:
- Recomputed the primary E2 tier AUROCs (from saved seed-0 cluster-disjoint
  predictions) and retrained the E3 within-architecture AUROCs (10 seeds,
  fold-weighted, exact e3v2 procedure) after removing all **2,008** v1-locked
  proteins present in the benchmark (**12 of 85** within-architecture proteins).
- Decision rule **H6** satisfied: E2 tier AUROCs essentially unchanged
  (architecture rule vs generic 0.994→0.995; ESM2-35M 1.0→1.0; length 0.952→0.955);
  E3 within-architecture AUROCs moved ≤~0.03 (ESM2-35M 0.779→0.785 — still no
  reliable separation; BLAST 0.845→0.866, still the homology upper bound). No
  method that had failed to separate immune from developmental receptors did so
  once the proteins were excluded. The `full_resaved` recomputation reproduces the
  published E3 values, validating the procedure.
- Reported in Methods (one sentence, all numbers templated from
  `results/sensitivity_locked.json`) + new Supplementary Table S6. Script added to
  `run_all.py`.

### MODERATE 2 — homology control admittedly imperfect (FRAMING TIGHTENED)
The cluster-disjoint protocol does not fully remove cross-fold similarity (stated
in Methods and limitation 6; BLAST framed as an upper bound). Not an error, but a
reviewer may read it as undercutting the "homology-controlled" framing.
**Fix:** added a clause making explicit that the conclusions hold at both ends of
the bracket — random (leakage-inflated) and cluster-disjoint (homology-controlled)
— so they do not rest on fully eliminating cross-fold similarity. The paper never
claimed perfect control; this states the robustness directly.

### MINOR — permutation p printed as "p 0.000" (FIXED)
BLAST permutation p = 0.0005 (= 1/2,000 floor) rendered as "0.000" under the `f3`
format; a permutation p cannot be 0. Switched that placeholder to the `p` format,
now renders "p <0.001".

### MINOR — duplicate `tableS4_` prefix (FIXED)
Two supplementary files shared the `tableS4_` prefix. Renamed the bibliographic
provenance file to `supplementary/fps_audit_reference_set.csv` (via `git mv`) so
only `tableS4_fps_predictor_audit.csv` is "Table S4"; updated the reference in
`scripts/audit_summary.py`.

### MINOR — Table 5 mixes operating points (CAPTION CLARIFIED)
PRGminer appears as a raw call rate (default 0.5) alongside retrained methods'
sensitivities at fixed 95% specificity. Already disclosed in Methods and the row is
labelled "call rate"; added to the Table 5 caption that the PRGminer row is a raw
call rate at its default 0.5 threshold and is not directly comparable to the
calibrated sensitivities.

## Known human blockers (not graded)
AUTHOR_1/AUTHOR_2, AFFILIATION, CORRESPONDING_AUTHOR, REPOSITORY_URL, DOI (Zenodo),
FUNDING, CRediT.

## Verdict
**MODERATE** (two disclosed-limitation issues), otherwise MINOR-only. No
FATAL/MAJOR; every recently-revised claim reconciles exactly with the results
files. MODERATE 1 addressed with a pre-registered, decision-ruled sensitivity
analysis (conclusions robust); MODERATE 2 framing tightened; all MINORs fixed.
Gates re-pass (check_numbers, style_lint, render 160/160); abstract 347/350; main
text 6,855; DOCX/PDF rebuilt. Streak remains 0 — two consecutive MINOR-only cycles
still required (R29, R30).
