# NEGATIVE RESULTS (ideas that failed and why)

## 2026-11-29 — C1 (conformal intervals + FDR-controlled selection for genomic prediction under breeding shift) ABANDONED before any experiment
- Reason: sibling overlap discovered at the pre-freeze recheck (E.2b.5). f_1 chose "FDR-controlled conformal selection of breeding candidates robust to relatedness/population shift" on EasyGeSe (updated 21:55Z); f_3 chose "environment-level conformal prediction intervals for untested environments" on G2F + SoyNAM (22:00Z). f_4 has the higher N, so f_4 changes direction.
- Excluded for f_4 from now on: conformal/uncertainty methods for genomic prediction or selection; primary datasets EasyGeSe, SoyNAM, G2F.
- Work kept for reuse: data download/checksum tooling, journal selection, benchmark reference set and scoring (same journal), literature on GP evaluation.
- E5 domain deletion: pre-registered that deleting the architecture-defining domain would drop the released R-probability more than a length-matched control. Refuted: deletion of the defining domain (incl. NB-ARC) barely changes the call (98.5% of NLRs still R); the signal is distributed dipeptide composition, not localized to the immune domain. Kept as a finding (strengthens the composition-readout conclusion).
- E3 "fragile homology" (0.616 drop-dominant) from session-1 code: artifact of an adaptive fold-count bug; corrected to robust 0.776. Old framing discarded.
