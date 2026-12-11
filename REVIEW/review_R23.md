# Independent Review R23 — E5 LRR/ectodomain ablation (amendment A10)

**Provenance:** Independent general-purpose subagent reviewer; completed.

## Verdict: no FATAL, no MAJOR. 1 MODERATE (fixed) + 3 MINOR (fixed).

Reviewer-confirmed clean:
- Pre-registration genuine: A10 prereg (1d0cfff, touches only PREREGISTRATION.md)
  strictly precedes implementation (7df2bb9).
- Traceability: check_numbers PASS; every A10 number is a placeholder resolved from
  results/e5_ablation.json lrr_groups.
- Code correct: _shuffle_within preserves single-residue composition and length;
  _merge correct; post-NB-ARC = C-terminal to last NB-ARC hit; joint leaves the
  N-terminal intact. No statistical/coding error.
- Controls honest: McNemar underpowered for the large regions (not cited); the
  paper correctly rests on the composition/length-preserving shuffle; delete-
  confounds-length stated; joint 37%→~63% survive stated honestly.

## Findings and resolution

- **MODERATE — "localise to the LRR" overreached.** The positional post-NB-ARC
  region averages ~68% of the protein (751/1110 aa), so scrambling it cannot pin
  the 28% flip to the LRR specifically vs other C-terminal residues. → FIXED:
  Results now reports the region size (751 of 1,110 residues, ~two-thirds) and
  states it "contains the LRR but is not confined to it"; the claim is reframed to
  "places the signal in the C-terminus rather than isolating the repeats"; H5,
  Discussion and the Figure 8 legend/axis label updated to match ("C-term, incl.
  LRR").

- **MINOR — "26 receptor kinases" imprecise** (LRR-RLK + LRR-RLP; RLPs have no
  kinase). → FIXED: "LRR ectodomain receptors (receptor kinases and receptor-like
  proteins)".

- **MINOR — kinase arm (n=41) vs ectodomain arm (n=26) are different subsets.** →
  FIXED: Results and Figure 8 legend now state they are a different, non-paired
  subset, not a within-protein comparison.

- **MINOR — "preserves amino-acid composition" could mislead** (shuffle disrupts
  dipeptide/k-spaced order the models use). → FIXED: added a clause noting the
  shuffle preserves single-residue composition but scrambles the dipeptide and
  k-spaced-pair order composition predictors exploit.

## Classification
This cycle had 1 MODERATE (fixed), so it is a fix cycle, not MINOR-only. Two
further consecutive MINOR-only cycles (R24, R25) are needed to re-earn the J.5
exit on the A10 manuscript.

Gates after fixes: render 145/145, check_numbers PASS, style_lint PASS; abstract
350/350; main text 6,681; DOCX/PDF rebuilt; 8 figures.
