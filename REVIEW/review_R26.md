# Review R26 — independent adversarial full-manuscript pass (A10 manuscript)

**Provenance:** Independent reviewer subagent (fresh context), task id
`a5f5c92255791c805`, 2026-12-11. Ran both gates and hand-re-derived every
headline number from the JSON/CSV (explicitly distrusting `check_numbers`'
substring matching). Confirmed the R25 fixes (MAJOR audit re-scope, abstract
primary-arm-first, Table S5 precision rows, Table 5 PRGminer row, 86%→82%) all
landed in commit `bacb158` and introduced no new numeric errors.

This review found **one MODERATE** (an over-claim the R25 audit re-scope itself
introduced), so the MINOR-only streak did not advance. The MODERATE and the
labelling MINOR were fixed.

## Automated gates (reviewer re-ran)
- `check_numbers.py`: **PASS** (typed numbers 43; not-traceable empty).
- `style_lint.py`: **PASS** ("significant" 0; 210 sentences, mean 34.9, SD 20.8).

## Findings and fixes

### MODERATE — unsupported "most-cited" audit-selection claim (FIXED)
The R25 audit re-scope added "taken as the most-cited such articles over the
period surveyed." No artifact documents a reproducible citation-ranked selection:
`literature/search_log.csv` covers an abandoned topic (conformal/genomic
prediction), not this audit; `PREREGISTRATION.md` and `journal_selection/`
contain no query/date/pool for the 16-article set; and the reference-set citation
counts are 0–11 and span 2024–2026, so a "most-cited" framing is both
undocumented and implausible (five current-year articles cannot be "most-cited").
**Fix:** reworded to an honest, non-quantitative basis — "a convenience sample of
16 recent (2024–2026) Frontiers in Plant Science Original Research articles that
apply machine learning to plant molecular sequences, listed in full in
Supplementary Table S4." The year span is now computed from the reference-set
table (`results/fps_audit_summary.json` `year_min`/`year_max`) rather than typed,
and the summary-file note no longer claims "citation-ranked." The substantive
audit claims (conditioned on the 9 with splits / 6 with negatives) are unchanged.

### MINOR — "implied genome-scan precision" label (FIXED)
The implied-precision PPV is derived from R-vs-generic sensitivity/specificity, so
it is precision against generic proteins, not a genome-wide precision inclusive of
the architecture-sharing developmental receptors (the paper's central confound).
The text already caveats this in the same sentence, but the label could mislead.
**Fix:** renamed to "the implied precision of a proteome scan against generic
proteins …" in Methods and to "Implied proteome-scan precision against generic
proteins …" in the Table S5 row labels.

### MINOR — within-architecture negative result doubly under-powered (NO CHANGE NEEDED)
11 clusters and only the two smallest ESM2 models (8M/35M). Disclosed in
limitations 2 and 9 with conclusions softened to "undecided"/"absence of
evidence." Reviewer confirmed this is correctly handled, not a defect.

### MINOR — check_numbers is a weak provenance gate (NOTED, NOT A MANUSCRIPT DEFECT)
Substring matching against the pooled corpus; the reviewer re-derived all
headline numbers by hand and they check out. Noted for the record; the manuscript
numbers are sound.

## Known human blockers (not graded)
AUTHOR_1/AUTHOR_2, AFFILIATION, CORRESPONDING_AUTHOR, REPOSITORY_URL, DOI (Zenodo),
FUNDING, CRediT.

## Verdict
**MODERATE** (one issue, the "most-cited" claim the previous fix introduced),
otherwise MINOR-only. No FATAL/MAJOR; prior MAJOR+2 MODERATE confirmed fixed.
The MODERATE and labelling MINOR are now fixed; gates re-pass (check_numbers,
style_lint, render 151/151); abstract 347/350; main text 6,757; DOCX/PDF rebuilt.
Streak remains 0 — two consecutive MINOR-only cycles still required (R27, R28).
