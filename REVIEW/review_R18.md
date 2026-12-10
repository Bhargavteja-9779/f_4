# Independent Review R18 — new experiment E5 (causal domain-ablation audit)

**Provenance:** Conducted by an independent general-purpose subagent reviewer
(fresh eyes on the newly added E5 only). It completed successfully (unlike the
earlier subagent reviewers that hit the usage limit). Verbatim verdict below.

## Verdict: no FATAL, no MAJOR; 2 MODERATE, 2 MINOR.

Confirmed PASS by the reviewer:
- Pre-registration genuine and before results (git: A9 prereg f583d42 precedes
  E5 code+results abcd04a).
- Traceability: all 42 typed numbers trace to results files (check_numbers PASS).
- Statistics: McNemar exact via binomtest(b, b+c, 0.5, greater) correct
  (RLK b=12,c=0 → p=2.4e-4; NLR b=0,c=6 → p=1.0); seed-0 pre-registered, RLK
  control 0 across all 10 seeds so seed-0 non-arbitrary.
- Design: delete / length-matched-random-delete / in-place-shuffle triangulation
  cleanly isolates domain sequence pattern from length, composition and position.
  No confound.

## Findings and resolution

- **MODERATE — primary/secondary hierarchy dropped.** A9 designates NLR (n=408)
  the *primary* analysis and RLK (n=41) *secondary*; the primary causal test
  FAILED and the positive result is the secondary arm, but the manuscript
  presented the two arms co-equally. → FIXED: Results now leads with the NLR
  primary arm (not supported) then the RLK secondary arm (supported); Discussion
  and abstract state the primary(NLR)/secondary(RLK) structure explicitly.

- **MODERATE — RLK n=41 small-sample caveat not at the claim.** → FIXED: Results
  now states the kinase arm rests on 41 proteins with 12 discordant pairs (large,
  seed-stable effect but small sample); abstract carries "(n = 41)"; rejection_risk.md
  §10b documents it.

- **MINOR — LRR attribution untested** ("carried by leucine-rich repeats"). →
  FIXED: added "(though not directly tested here)".

- **MINOR — "about a third"** mildly generous for 29.3/29.5%. → FIXED: changed to
  "about 30%" in Discussion and abstract.

## Classification of this cycle
This cycle surfaced 2 MODERATE issues, so it is NOT a MINOR-only cycle; it is a
fix cycle. The J.5 clock requires two further consecutive MINOR-only cycles on
the corrected manuscript (R19, R20).

Gates after fixes: render 125/125, check_numbers PASS (42 numbers), style_lint
PASS; abstract 350/350 words; main text 5,916; DOCX/PDF rebuilt.
