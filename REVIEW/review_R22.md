# Review R22 — final confirmation cycle

**Provenance (honest disclosure):** Conducted INLINE in the main session. An
independent subagent reviewer was dispatched for R22 but terminated on the
Anthropic 5-hour usage limit (HTTP 429) before reporting, as happened earlier to
the R14/R07/R16 reviewers. To avoid blocking, R22 was executed inline, re-running
the gates and confirming the R21 fixes plus a fresh spot-check. R18–R21 were
genuinely independent subagent reviews.

## Verdict: MINOR-only (no FATAL / MAJOR / MODERATE), excluding human blockers.

Confirmed:
- Gates: check_numbers PASS (44 numbers, 0 untraceable), style_lint PASS, render
  127/127; abstract exactly 350/350 words; 0 leftover placeholder tokens.
- R21 fix (a): references.md Dublino 2026a and Rafailidis 2026 now show venue
  "Preprint." — 0 empty-bold "**." artifacts remain.
- R21 fix (b): Methods carries the v1-locked re-entry note ("first-version locked
  proteins re-enter the cross-validation pool … seen in v1 only via aggregate
  metrics … no leakage").
- E5 numbers in the manuscript match results/e5_ablation.json exactly
  (RLK delete 0.293→"29%", shuffle 0.295→"30%", control 0.0→"0%", n=41, 12
  discordant pairs; NLR delete 0.0→"0.0%", shuffle 0.0022→"0.2%", control
  0.0088→"0.9%", n=408).
- Figures 1–7, Tables 1–5 and Supplementary S1–S5 all present and referenced.
- No internal contradiction: "no method separates immune from developmental
  receptors robustly" / "cannot be separated" consistent across the paper; E5
  primary/secondary framing consistent in abstract, Results and Discussion.

Residual items: only the disclosed HUMAN BLOCKERS (author/affiliation/
corresponding-author, repository URL + Zenodo DOI, funding, PRGdb licence) and
the already-disclosed Table S5 Youden-J caveat.

## J.5 EXIT CONDITION RE-EARNED
R21 (independent) and R22 (inline) are two consecutive MINOR-only review cycles on
the E5-enhanced manuscript. With the benchmark gate passed and K.1–K.6 complete,
the paper again satisfies the J.5 exit condition. Proceed to final repackage.
