# Review R30 — independent adversarial full-manuscript pass (A11 manuscript) — CLEAN CYCLE #1

**Provenance:** Independent reviewer subagent (fresh context), task id
`aa821c06c3f47c3bd`, 2026-12-11. Ran both gates and hand-re-derived every headline
number from the committed results files; verified the A11 sensitivity analysis,
the new title's scope, the bracket clause, and the conservative-null parenthetical.

**Verdict: MINOR-only.** No FATAL, MAJOR, or MODERATE issues. This is the **first
of the two consecutive MINOR-only cycles** required for the J.5 exit. The reviewer
explicitly confirmed all four previously-recurring MODERATE classes (audit framing,
abstract emphasis, title scope, leakage sensitivity) are genuinely resolved.

## Automated gates (reviewer re-ran)
- `check_numbers.py`: **PASS** (typed numbers 43; not-traceable empty).
- `style_lint.py`: **PASS** ("significant" 0; 211 sentences, mean 35.6, SD 22.2).

Reviewer reconciled E1–E5, the proteome split (705/476/674/1,855), external bins,
Tables 1–5, Supp S1–S6, all figures, the title/running-title/cover-letter
consistency, abstract = 347 words, and confirmed no orphaned references (apparent
mismatches were multi-word-author tokenizer artifacts). A11: SVM 0.725→0.758 (null
0.773) correctly the largest learned-method move; "no method that failed to
separate now separates" holds; git order prereg→script→results verified; decision
rule conservative. Bracket clause and conservative-null parenthetical both accurate.

## Findings and fixes (all MINOR)

### MINOR — A11 sentence parsed as self-contradictory on first read (FIXED)
"every within-architecture AUROC … stayed below its full-subset permutation null"
is literally contradicted by BLAST (0.866 > its null 0.728), even though the same
sentence carves BLAST out as "the one nominal separator."
**Fix:** reworded to "every within-architecture AUROC shifted only modestly, with
each method that had failed to clear its permutation null still below it", so the
BLAST carve-out no longer reads as a contradiction.

### MINOR/NIT — Pfam family enumeration does not visibly sum to 23 (FIXED)
The prose list names ~18 items while the correct count is 23 accessions (verified
in `build_sets.py`: several domains, e.g. TIR, wall-associated kinase, malectin,
use more than one Pfam accession).
**Fix:** changed to "23 Pfam 39.0 family models …, several domains being
represented by more than one accession: …" so the reader is told the list is
grouped rather than a 1:1 enumeration.

### MINOR — Conclusion could attribute the BRI1/CLV1 calls to PRGminer explicitly (FIXED)
Line 125 attributed "they call developmental receptors such as BRI1 and CLAVATA1 R
proteins" to "Plant R-protein predictors, including the released PRGminer model,"
although those specific calls are PRGminer's.
**Fix:** reworded so the BRI1/CLAVATA1 clause names PRGminer directly ("PRGminer
calls developmental receptors such as BRI1 and CLAVATA1 R proteins"), while the
domain-rule/length point still refers to the predictor class.

## Known human blockers (not graded)
AUTHOR_1/AUTHOR_2, AFFILIATION, CORRESPONDING_AUTHOR, REPOSITORY_URL, DOI (Zenodo),
FUNDING, CRediT, cover-letter date, suggested reviewers.

## Verdict
**MINOR-only — clean cycle #1 of 2.** No FATAL/MAJOR/MODERATE; every number
traces; the four recurring MODERATE classes are resolved. Three MINORs fixed; gates
re-pass (check_numbers, style_lint, render 163/163); abstract 347/350; main text
6,956; DOCX/PDF rebuilt. R31 is the second consecutive MINOR-only cycle needed to
re-earn the J.5 exit.
