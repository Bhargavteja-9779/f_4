# Review R31 — independent adversarial full-manuscript pass (A11 manuscript) — CLEAN CYCLE #2 → J.5 EXIT RE-EARNED

**Provenance:** Independent reviewer subagent (fresh context), task id
`a7797985d6ed819c3`, 2026-12-11. Ran both gates and hand-re-derived every headline
number from the committed results files; verified the three R30 fixes introduced no
regression.

**Verdict: MINOR-only.** No FATAL, MAJOR, or MODERATE issues. This is the **second
of two consecutive MINOR-only cycles** (with R30), so the J.5 exit condition is met.

## Automated gates (reviewer re-ran)
- `check_numbers.py`: **PASS** (typed numbers 43; not-traceable empty).
- `style_lint.py`: **PASS** ("significant" 0; 211 sentences, mean 35.7, SD 22.4).

Reviewer re-derived E1–E5, the proteome split (705/476/674/1,855), external bins,
Tables 1–5, Supplementary S1–S6, all figures, abstract = 347 words, and
cover-letter/title consistency; confirmed no untraceable numbers, no
Abstract/Results/Discussion/Conclusion contradiction, no statistical error, no
unsupported causal language (NLR primary ablation null and n=41 kinase caveat
honest), no leakage under-statement, no baseline-weakening. Bonus internal
consistency checks (41 RLKs = 56 − 15 kinase-less LRR-RLPs; 408 ≤ 410 NLRs called R)
all reconcile.

## The three R30 fixes — all confirmed correct, no regression
- **(a)** A11 locked-sensitivity sentence internally consistent and every number
  matches `sensitivity_locked.json`/`statistics_v2.json` (2,008 locked; 12 of 85
  removed; SVM 0.725→0.758 null 0.773 is the largest learned move; ESM2-35M
  0.779→0.785 null 0.790; BLAST→0.866 correctly excluded from the "below-null" set;
  "nulls not recomputed = conservative" defensible).
- **(b)** "23 Pfam 39.0 family models … several domains represented by more than one
  accession" — exactly 23 unique PF accessions in `build_sets.py`; wording accurate.
- **(c)** Conclusion attributes the BRI1/CLAVATA1 calls to PRGminer explicitly while
  keeping the domain-rule/length point at the predictor-class level; consistent with
  the title and limitation 10.

## Findings (all MINOR)

### MINOR — cover-letter wording "developmental receptor kinases" (FIXED)
The cover letter described the 69 developmental receptors as "developmental receptor
kinases," but N_dev includes 7 LRR-RLPs (receptor-like proteins, not kinases); the
manuscript body correctly says "developmental receptors."
**Fix:** cover letter now reads "developmental receptors (receptor kinases and
receptor-like proteins)." Re-rendered; gates still PASS.

### MINOR — title/abstract plural "predictors" (DISCLOSED, NO CHANGE)
Only PRGminer was run as released; the others are retrained feature-family
surrogates. Explicitly caveated in limitation 10 and the Conclusion. The reviewer
graded this "disclosed rather than hidden … not a blocker." No change.

## Known human blockers (not graded)
AUTHOR_1/AUTHOR_2, AFFILIATION, CORRESPONDING_AUTHOR, REPOSITORY_URL, DOI (Zenodo),
FUNDING, CRediT, cover-letter date, suggested reviewers.

## Verdict
**MINOR-only — clean cycle #2 of 2. J.5 exit condition met** (two consecutive
MINOR-only full review cycles: R30 + R31; benchmark gate passes; check_numbers,
style_lint, verify_state all PASS; pre-registration precedes results for A9/A10/A11,
git-verified). The one MINOR is fixed; the other is a disclosed, non-blocking
title-scope caveat. The manuscript is numerically sound, internally consistent, and
reproducible. Remaining work is the human blockers only.
