# Response to Reviewer R10 (Associate Editor) — cycle 2

Recommendation received: MAJOR REVISION (FATAL 0, MAJOR 2, MODERATE 4, MINOR 3). All points verified against the repository before action; all actionable items fixed. Author/affiliation/DOI/funding placeholders and the PRGdb reuse-licence confirmation remain HUMAN BLOCKERs (see STATE/HANDOFF.md).

## MAJOR

- **R10-1 (ESM2-35M exceeds its null; prose claimed the opposite).** CONFIRMED and FIXED. ESM2-35M seed-0 AUROC 0.7937 > null 95th percentile 0.7897 (permutation p 0.042). The abstract, Results and Discussion previously stated the learned methods "stayed inside their nulls." Rewritten honestly: ESM2-35M reaches its null's upper tail at seed 0 (p 0.042) but does not survive Holm correction across the six methods (p 0.21) and its ten-seed mean (0.779) falls back inside the null; the other learned methods stay inside their nulls at every seed. Conclusion ("undecided whether a learned signal exists") unchanged and now consistent with the numbers.

- **R10-2 (external PRGdb 5.0 set not reproducible).** CONFIRMED and FIXED. `prgdb/PRGdb5_ReferenceResistanceGenes.fasta.gz` was present but absent from the download script and checksum manifest. Added to scripts/get_data_rprot.py from the verified URL https://prgdb.org/prgdb5/ReferenceResistanceGenes.fasta.gz (confirmed byte-identical to the local copy, SHA-256 b15790cb…), added to the VERSIONED set, and recorded in data/checksums_rprot.sha256 (verifier now reports OK). The keystone external result is now regenerable.

## MODERATE

- **R10-3 (inconsistent permutation counts).** FIXED. Methods now states 2,000 permutations for BLAST/ESM2/length and 200 for RF/SVM (amendment A7); Results matches; the over-general "null centred near 0.68" is replaced by method-specific null means (0.42–0.68) and 95th percentiles (0.71–0.79). Pre-registration A7 rewritten (was self-contradictory 500 vs 200) and A7b added documenting the retrain jackknife replacing the score-level bootstrap.
- **R10-4 (placeholders + PRGdb licence).** PARTIALLY FIXED / HUMAN BLOCKER. Repository URL, DOI, author, affiliation, correspondence and funding are genuine human-supplied items (recorded as HUMAN BLOCKERs in HANDOFF). PRGdb reuse terms are not explicitly posted by the database; DATASETS.md flags this honestly as HUMAN TO CONFIRM before submission.
- **R10-5 (stale DATASETS.md).** FIXED. Regenerated for the v2 benchmark: P_imm_exp 64 (+RefPlantNLR 407 = 471 immune positives), N_dev 69, D_dual 17, N_gen 9,567; immune term GO:0006952 (A1 broadened from GO:0098542); IEP/NOT exclusion and the D_dual class documented.
- **R10-6 (first-page counts + section).** FIXED. The DOCX title page states section (Frontiers in Plant Science, Plant Bioinformatics), word count (4,972), abstract words (310), figures (6) and tables (5); front matter names the target section; the guidelines-file scope note corrected from Plant Breeding/genomic-selection leftovers to Plant Bioinformatics.

## MINOR

- **R10-7 (citation/encoding slips).** FIXED. In-text "Duhan et al., 2025" → "Duhan and Kaundal, 2025" (two-author paper); references: Altschul author list restored; Calle García year reconciled to 2022 (NAR vol 50) in list, DATASETS and in-text; Cesari "integrated decoy" mojibake repaired.
- **R10-8 (counter-evidence is a preprint).** FIXED. DREM now flagged in the Discussion as "a preprint not yet peer-reviewed."
- **R10-9 (numeric looseness).** FIXED. "ESM2 embeddings and BLAST stayed near 0.95" → ESM2 ≈0.91 and BLAST ≈0.95, stated separately.

All checks after revision: render 107/107 placeholders, CHECK_NUMBERS PASS (39 typed numbers traceable), STYLE_LINT PASS.
