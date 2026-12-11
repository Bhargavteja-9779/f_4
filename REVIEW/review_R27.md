# Review R27 — independent adversarial full-manuscript pass (A10 manuscript)

**Provenance:** Independent reviewer subagent (fresh context), task id
`a05acdac2d1893e1f`, 2026-12-11. Ran `check_numbers.py`, `style_lint.py` and
`verify_state.py`, and hand-re-derived every headline number from the JSON/CSV
(explicitly distrusting `check_numbers`' substring matching). Confirmed the R25
and R26 fixes all landed and reproduce.

Found **one MODERATE** (M1, an internal coding inconsistency in the audit table)
plus three MINORs. M1 and the actionable MINOR (m2) were fixed; m3/m4 required no
manuscript change. Streak stays at 0.

## Automated gates (reviewer re-ran)
- `check_numbers.py`: **PASS** (typed numbers 43; not-traceable empty).
- `style_lint.py`: **PASS** ("significant" 0; 210 sentences, mean 34.9, SD 20.9).
- `verify_state.py`: **OK**.

Reviewer independently reproduced: PRGminer 468/471, 68/69, 17/17, 417/9567→4.4%,
16/471→3.4%, external 18/23→78%; Table 3 AUROCs; E3 BLAST 0.845→0.609 (Holm
0.003), ESM2-35M 0.794 vs q95 0.790 (Holm 0.212); proteome 1,855 = 705+476+674,
705/729; external bins; locked S3 (exactly 2 methods exclude 0.5); figs 1–8,
Tables 1–5, Supp S1–S5 all present. No FATAL/MAJOR; no untraceable headline
number; causal language correctly restricted to the secondary RLK arm.

## Findings and fixes

### M1 — MODERATE — internal inconsistency in the audit table (FIXED)
In `tableS4_fps_predictor_audit.csv`, the maize-stress article
(10.3389/fpls.2025.1611784) was coded `homology_controlled_split = NA` yet
`independent_test = "y (single random 20% split)"` — the one row where an
independent test coexisted with an NA split code. This made the prose "the 9 that
evaluated on a held-out split" fragile (counting by held-out split would differ
from the split-column non-NA count).
**Fixes:**
1. Recoded the maize cell truthfully to "n (single random 20% split;
   expression-based gene ranking, not sequence-identity controlled)" — the paper
   did use a split and it was not identity-controlled. No row now has
   `independent_test=y` with an NA split code (verified).
2. Reworded the Introduction audit sentence to the robust universal claim that
   holds regardless of the NA/n boundary: "none of the 16 used an identity-clustered
   split as the evaluation unit, and among the 6 that trained against a defined
   negative set, none used negatives that share domain architecture with the
   positives." Both zeros are exact across all 16 articles (0 identity-clustered
   splits; 0 architecture-sharing negatives), so the claim no longer depends on a
   fragile subset integer. The `n_with_negatives=6` count is robust (those 6
   unambiguously define a positive/negative set).

### m2 — MINOR — released per-gene Arabidopsis file could not reproduce the 476/674 split (FIXED)
`results/release/E4_arabidopsis.csv.gz` was a stale v1 artifact that collapsed
cytoplasmic kinases into `arch="none"`, so the 476 cytoplasmic-kinase vs 674 other
split (and the 2.4% figure) could not be reproduced from that file alone. The
statistics are computed from `results/runs_v2/E4/arabidopsis_v2.csv.gz`, which
carries the `cytoplasmic-kinase` label and reproduces every number
(511 cytokinases, 476 called; 27,640 other, 674 called; 1,855 total — verified).
**Fix:** refreshed `results/release/E4_arabidopsis.csv.gz` to the v2 file so the
released per-gene artifact matches the Results and the Data Availability promise.

### m3 — MINOR — check_numbers is a weak provenance gate (NOTED, PROCESS)
Substring matching against a pooled corpus; can pass spuriously. The reviewer
hand-re-derived every headline number and found none untraceable, so the
manuscript is clean. No manuscript change; the harsh-review loop (independent
hand re-derivation each round) is the real provenance guard.

### m4 — MINOR — Pfam/UniProt citation-year vs release-version nuance (NO CHANGE)
"Pfam 39.0 (Paysan-Lafosse et al., 2024)" and "UniProtKB/Swiss-Prot release
2026_04 (UniProt Consortium, 2024)" each cite the canonical resource paper while
naming the specific data release actually used (Pfam-A 39.0 is the downloaded
version, checksum logged in `data/checksums_rprot.sha256`). Citing the standard
database reference alongside a specific, later release is accepted practice and
the reproducible fact (the release used) is stated. Left as-is.

## Known human blockers (not graded)
AUTHOR_1/AUTHOR_2, AFFILIATION, CORRESPONDING_AUTHOR, REPOSITORY_URL, DOI (Zenodo),
FUNDING, CRediT.

## Verdict
**MODERATE** (one issue, M1 — the audit-table coding inconsistency), otherwise
MINOR-only. No FATAL/MAJOR; all prior fixes confirmed landed. M1 and m2 now fixed;
gates re-pass (check_numbers, style_lint, verify_state, render 151/151); abstract
347/350; main text 6,752; DOCX/PDF rebuilt. Streak remains 0 — two consecutive
MINOR-only cycles still required (R28, R29).
