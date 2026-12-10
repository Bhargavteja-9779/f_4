# Independent Review R20 — final adversarial pass (fresh angles)

**Provenance:** Independent general-purpose subagent reviewer; completed. Tasked
to find what earlier rounds missed and to confirm the R19 fixes.

## Verdict: no FATAL, no MAJOR. One MODERATE (fixed) + MINOR (fixed/noted).

Confirmed by reviewer: R19 fixes (a) abstract primary/secondary and (b)
"(NLR, RLK, RLP or TIR-only)" both present and correct; all E1–E5/external/
proteome numbers trace to JSON; no internal numeric contradiction; Discussion
restraint proportionate ("undecided not closed" justified by ~0.79 MDE; DREM
flagged preprint); check_numbers PASS, style_lint PASS.

## Findings and resolution

- **MODERATE — external retrained-predictor thresholding missing from Methods.**
  The Table 5 generalisation result (ESM2 ~96% vs homology 0%) depends on a
  calibration-negative split, refit, and a 95%-specificity threshold that
  appeared only in Results/Table 5 caption and prereg A4, not the Methods body.
  → FIXED: added the full procedure (20% calibration clusters, refit, 95%-spec
  threshold, PRGminer at default 0.5, single logged access) to Methods
  "Identity clusters, splits and external set".

- **MINOR — implied-precision computation not in Methods.** → FIXED: added a
  clause to the same Methods paragraph (ESM2-35M seed-0 operating point, 0.5
  threshold, PPV at 1/5/10% prevalence → Table S5).

- **MINOR — RefPlantNLR "415" vs 407 entering the benchmark unexplained.** →
  FIXED: Methods now says "407 of which remained as unique sequences after exact
  duplicates were collapsed" (verified: 407 RefPlantNLR + 64 Swiss-Prot = 471).

- **MINOR — E5 n=41 kinase arm absent from the limitations list.** → FIXED: added
  as the eleventh limitation (41 kinases, 12 discordant pairs; secondary arm;
  primary NLR arm found NB-ARC not necessary).

- **MINOR — "evaluated once" vs 4 access-log rows.** → FIXED: Methods now says
  "The v2 external set was evaluated once"; the v1 accesses are history
  (Supplementary Table S3), already disclosed in amendment A2.

- **MINOR — Generative-AI statement within Acknowledgments.** NOT changed:
  permitted by Frontiers policy; complete and accurate.

## Classification
This cycle surfaced one MODERATE (now fixed), so it is NOT a MINOR-only cycle; it
is a fix cycle. The J.5 clock requires two further consecutive MINOR-only cycles
on the corrected manuscript (R21, R22).

Gates after fixes: render 127/127, check_numbers PASS (44 numbers), style_lint
PASS; abstract 350/350; main text 6,111; DOCX/PDF rebuilt.
