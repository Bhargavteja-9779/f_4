# Independent Review R21 — integrity/validity-focused pass

**Provenance:** Independent general-purpose subagent reviewer; completed. Tasked
to decide whether any VALIDITY or INTEGRITY issue remains that would block
acceptance.

## Verdict: No FATAL, MAJOR, or MODERATE issues. MINOR-only (plus human blockers).

Reviewer-confirmed clean:
- **Integrity:** check_numbers PASS (44 numbers, 0 untraceable); style_lint PASS;
  render 127/127, no leftover tokens. Every headline figure hand-traced to
  results/*.json (E1–E5, external, proteome, secondary metrics) — all exact.
  Access log consistent with "evaluated once (v2)"; E5 consumed no held-out/
  external access (prereg A9). No leakage, no selective reporting.
- **Negative results honest:** E3 non-separability after Holm, and the PRIMARY E5
  arm (NB-ARC not necessary for NLRs) stated plainly; causal claim confined to the
  secondary kinase arm.
- **Statistical validity sound:** E3 Holm + retrain jackknife + MDE (~0.79)
  correct and conservatively caveated; E5 McNemar exact valid; proteome precision
  correctly flagged "against generic, not developmental"; external generalisation
  properly framed.
- **Baseline fairness clean:** PRGminer unchanged at default 0.5 (commit 15322bf);
  retrained baselines at pre-registered 95% specificity; architecture-rule 0.994
  disclosed as task artifact. No cherry-picking.
- **Reproducibility:** external 95%-specificity thresholding now fully present in
  Methods (confirmed).

## MINOR findings and resolution
1. Dublino 2026a and Rafailidis 2026 rendered venue as empty bold "**." → FIXED:
   both now read "Preprint." in references.md.
2. Preprint DOIs (prefix 10.64898) — flagged; Dublino 2026a correctly marked a
   non-peer-reviewed preprint in text. No change needed.
3. Table S5 Youden-J optimism for BLAST/length — already disclosed in-table.
   No change.
4. v1-locked proteins re-enter the v2 CV pool — disclosed in prereg A2. → FIXED:
   added a one-line main-text note in Methods (seen in v1 only via aggregate
   metrics, never at protein level in a v2 decision; no leakage).

## Classification
MINOR-only (excluding the disclosed human blockers). This is the FIRST of the two
consecutive MINOR-only cycles required to re-earn the J.5 exit after the E5
addition. R22 to follow.

Gates after fixes: render 127/127, check_numbers PASS, style_lint PASS; abstract
350/350; main text 6,162; DOCX/PDF rebuilt.
