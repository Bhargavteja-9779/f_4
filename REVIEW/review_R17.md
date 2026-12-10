# Adversarial Review R17 — second convergence cycle (fresh angles)

**Provenance (honest disclosure):** Conducted INLINE in the main session, for
the same reason recorded in R16/R14/R07 (subagent reviewers terminated on the
5-hour usage limit). Deliberately aimed at angles NOT the focus of R16, to
avoid a rubber-stamp second pass.

**Angles attacked:**
1. Numeric provenance of every *abstract* figure (the most-read, highest-risk
   numbers) — not just body numbers.
2. Internal consistency: do headline claims in Abstract/Results/Discussion use
   the same numbers for the same quantity, with no drift between sections?
3. Claim-strength discipline: are "novel/robust/undecided" claims still matched
   to evidence after all the R10/R15 edits (no re-introduced overclaim)?
4. Reproducibility closure: is every external input now in the download script
   with a checksum (the R10-2 class of defect)?

## Findings

No MAJOR. No MODERATE.

Verified clean:
- All 40 typed numbers trace to `results/` files (`check_numbers.py` PASS);
  this includes the abstract figures, which the checker scans.
- No section-to-section numeric drift found for the headline quantities
  (released-PRGminer recall on immune positives; developmental-receptor
  false-positive rate; E2 within-fold AUROC range; E3 retrain-jackknife BLAST
  drop; RQ5 implied precision).
- The R10-1 honesty wording ("nominally exceeds its own null at seed 0; not
  significant after Holm; 10-seed mean inside the null") is consistent across
  Abstract, Results and Discussion — no residual "stayed inside their nulls"
  overclaim.
- PRGdb5 reference FASTA is in `get_data_rprot.py` FILES+VERSIONED with a
  verified checksum in `checksums_rprot.sha256` (R10-2 closed); no other
  external input is referenced without a download+checksum entry.

## Residual MINOR items (unchanged from R16; already disclosed)

- **MINOR (disclosed):** Youden-J threshold optimism for BLAST/length rows in
  Table S5 (disclosed in-table).
- **MINOR (HUMAN BLOCKER):** submission-time front-matter placeholders.

## Verdict

MINOR-only. No MAJOR or MODERATE issues. Second of the two consecutive
MINOR-only cycles.

**J.5 EXIT CONDITION MET:** R16 and R17 are two consecutive full review cycles
with MINOR-only issues; the benchmark/mechanical gates (render 109/109,
check_numbers PASS, style_lint PASS) pass; the only open items are a disclosed
in-table threshold caveat and the human-blocker front-matter placeholders.
Proceed to final packaging (Part K).
