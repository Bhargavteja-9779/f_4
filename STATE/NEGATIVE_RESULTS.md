# NEGATIVE RESULTS (ideas that failed and why)

## 2026-11-29 — C1 (conformal intervals + FDR-controlled selection for genomic prediction under breeding shift) ABANDONED before any experiment
- Reason: sibling overlap discovered at the pre-freeze recheck (E.2b.5). f_1 chose "FDR-controlled conformal selection of breeding candidates robust to relatedness/population shift" on EasyGeSe (updated 21:55Z); f_3 chose "environment-level conformal prediction intervals for untested environments" on G2F + SoyNAM (22:00Z). f_4 has the higher N, so f_4 changes direction.
- Excluded for f_4 from now on: conformal/uncertainty methods for genomic prediction or selection; primary datasets EasyGeSe, SoyNAM, G2F.
- Work kept for reuse: data download/checksum tooling, journal selection, benchmark reference set and scoring (same journal), literature on GP evaluation.
- (session 6 merge) E6 domain-deletion (imported from intelligent-euler): deleting the receptor-defining Pfam domain barely changes the released PRGminer R-call vs a length-matched control — pre-registered localized-domain-dependence prediction refuted; signal is distributed amino-acid/dipeptide composition. Kept as a finding. Strict exact-invariance under the dipeptide-preserving shuffle was withdrawn per its own failure criterion (max |ΔP| > 0.01 from PRGminer's non-overlapping dipeptide counting) and replaced by near-invariance.
