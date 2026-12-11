# Review R29 — independent adversarial full-manuscript pass (A10 + A11 manuscript)

**Provenance:** Independent reviewer subagent (fresh context), task id
`a2545bc5b312b1f49`, 2026-12-11. Ran both gates and hand-re-derived every headline
number. Explicitly verified the A11 sensitivity analysis end to end, including the
git ordering (prereg before results) and decision rule H6.

Found **one MODERATE** (title/abstract over-generalisation) plus five MINOR/NIT
items. The MODERATE and three actionable MINORs were fixed; two require no change.
Streak stays at 0.

## Automated gates (reviewer re-ran)
- `check_numbers.py`: **PASS** (typed numbers 43; not-traceable empty).
- `style_lint.py`: **PASS** ("significant" 0; 211 sentences, mean 35.2, SD 21.1).

Reviewer confirmed: all E1–E5 headline numbers reconcile exactly; figs 1–8,
Tables 1–5, Supp S1–S6 present; **A11 git order correct** (`b34bb38` prereg →
`65e6bd5` script → `10aeea9` results); **H6 stated and honestly met** (every
previously-failing method stays below its full-subset null after exclusion;
BLAST, the nominal separator, rising is consistent); bracket framing, p-value
fixes, FPS audit (single `tableS4_` file now), and Table 5 caption all clean;
external set accessed once; no FATAL/MAJOR.

## Findings and fixes

### MODERATE — title/abstract generalise to "predictors" (plural) while the direct released demonstration is PRGminer alone (FIXED)
Only PRGminer was run as released; the other tools are retrained feature-family
surrogates (disclosed in limitation 10, softened by "published-style"). The old
title — "Resistance-protein predictors flag developmental receptor kinases as
plant immune receptors" — reads as if all named predictors were run.
**Fix:** retitled to the thesis-level claim that every method tested supports
(released PRGminer, retrained composition/homology/PLM families, the architecture
rule, and the causal ablation): **"Resistance-protein predictors flag receptor
architecture, not immune function."** This matches the existing running title
("R-protein predictors and receptor architecture"), keeps the concrete
developmental-receptor-kinase demonstration in the abstract/body (where PRGminer is
named for the direct result), and no longer implies every tool was run on
developmental kinases. Cover-letter title updated to match.

### MINOR — selective illustration of the A11 moves (FIXED)
The Methods sentence cited ESM2-35M (0.779→0.785) and BLAST as the examples, but
the largest learned-method shift was the SVM (0.725→0.758). **Fix:** reworded to
report the SVM as the largest learned-method change (0.725→0.758, still below its
permutation null 0.773), keep ESM2-35M, and note BLAST (the nominal separator) rose
to 0.866 consistent with being a homology upper bound. No cherry-picking of the
smallest moves.

### MINOR — "both ends of the bracket" was loose for the within-architecture non-result (FIXED)
My R28 bracket clause claimed the conclusions hold at both ends (random +
cluster-disjoint). That is true for the architecture-detection result but NOT for
the within-architecture non-result, which under random splits is inflated by
leakage between relatives (SVM p=0.020, RF p=0.025). **Fix:** scoped the clause —
the architecture-detection results are the same at both ends; the
immune-versus-developmental comparison is reported strictly under cluster-disjoint
evaluation, because random splits inflate it as expected.

### MINOR — H6 null not recomputed on the reduced subset (CLARIFIED)
The excluded-subset (n=73) AUROCs are compared against the original full-subset
permutation thresholds, exactly as pre-registered; this is conservative. **Fix:**
added a parenthetical stating the nulls were not recomputed on the smaller set (a
conservative choice).

### MINOR — FPS audit is a soft convenience sample (NO CHANGE)
Reviewer confirmed the five headline counts the text relies on (16/10/0/6/0) are
all correct; only granular sub-field coding is soft, and the sample is already
disclosed as a heterogeneous convenience sample. No change.

### NIT — "23 Pfam 39.0 families" enumeration reads like ~19 on a naive count (NO CHANGE)
Reviewer verified it is in fact 23 accessions (`build_sets.py`: TIR ×2, WAK-group
×3, malectin ×2, etc.). Correct as written; no change.

## Known human blockers (not graded)
AUTHOR_1/AUTHOR_2, AFFILIATION, CORRESPONDING_AUTHOR, REPOSITORY_URL, DOI (Zenodo),
FUNDING, CRediT.

## Verdict
**MODERATE** (one issue — title/abstract over-generalisation), otherwise
MINOR-only. No FATAL/MAJOR; the A11 sensitivity analysis is confirmed correctly
pre-registered and honestly decision-ruled. MODERATE fixed (retitled); three MINORs
fixed/clarified; two need no change. Gates re-pass (check_numbers, style_lint,
render 163/163); abstract 347/350; main text 6,938; DOCX/PDF + cover letter
rebuilt. Streak remains 0 — two consecutive MINOR-only cycles still required
(R30, R31).
