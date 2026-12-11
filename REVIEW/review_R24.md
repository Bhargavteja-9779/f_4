# Review R24 — independent adversarial full-manuscript pass (A10 manuscript)

**Provenance:** Conducted by an independent reviewer subagent (fresh context, no
access to prior review state), task id `a8a638c016e655783`, 2026-12-11. The
subagent ran `check_numbers.py` and `style_lint.py` itself and cross-checked
every headline claim against the results files and figure-generation scripts.
This is the first of the two consecutive MINOR-only cycles required for the J.5
exit on the further-strengthened (amendment A10) manuscript.

## Scope
Full manuscript (`manuscript/manuscript.md`), with emphasis on whether the A10
softening revision (region size reported; "C-terminus that contains the LRR"
rather than "localises to the LRR") landed correctly and introduced no new
over-claim or numeric drift.

## Automated gates (reviewer re-ran)
- `check_numbers.py`: **PASS** — typed numbers 44; not-traceable set empty. Every
  typed number traces to a machine-generated file in `results/`.
- `style_lint.py`: **PASS** — banned word "significant" 0 occurrences; 209
  sentences, mean length 34.7, SD 20.7.

## Findings

### FATAL / MAJOR / MODERATE
None.

### A10 revision verification (reviewer-confirmed, not a defect)
- Results post-NB-ARC paragraph matches `e5_ablation.json` `NLR_post_nbarc`
  exactly: mean region length 751 of 1,110 residues (~two-thirds); shuffle-flip
  0.2819 → "28%", SD 0.020; delete 0.605 → "61%"; joint shuffle 0.367 → "37%",
  joint delete 0.721 → "72%"; NB-ARC shuffle 0.0022 → "0.2%".
- Figure 8 axis label confirmed in `scripts/make_figures.py` →
  "NLR: post-NB-ARC\n(C-term, incl. LRR)".
- RLK arm correctly described as the LRR-RLK/LRR-RLP positives (`RLK_lrr_ecto`
  n=26, 0% flip), a non-paired subset distinct from the n=41 kinase arm.
- Dipeptide/k-spaced-pair clause present; no residual "localises to the LRR"
  over-claim; Discussion mirrors the softened wording.
- Honest negatives intact: E3 ESM2-35M "did not survive Holm (p 0.21)"; BLAST
  0.845 → 0.609 off one cluster; E5 NLR NB-ARC not necessary (H4 not supported);
  A10 distributed remainder (63% survive joint shuffle); kinase n=41 small-sample
  caveat repeated in Results, Discussion and limitation 11.
- No internal contradictions across Abstract/Results/Discussion/Conclusion.
- No `{{...}}` placeholders or TODOs; figures fig1–fig8 (.png+.tiff), Tables 1–5
  (.csv+.md), Supplementary S1–S5 all present.

### MINOR (1) — FIXED
- **M1.** The manuscript uses two distinct n=26 sets — E3's "26 immune LRR
  receptors" (within-architecture LRR subset) and A10's "26 LRR ectodomain
  receptors" (LRR-RLK/LRR-RLP positives). The coincident count could confuse a
  skimming reader.
  **Fix applied:** the A10 sentence now reads "...the LRR-RLK and LRR-RLP
  positives, not the immune LRR subset of the within-architecture test above",
  explicitly distinguishing the two sets. (`manuscript/manuscript_src.md:107`.)

## Known human blockers (not graded)
AUTHOR_1/AUTHOR_2, AFFILIATION_PLACEHOLDER, CORRESPONDING_AUTHOR_PLACEHOLDER,
REPOSITORY_URL_PLACEHOLDER, DOI_PLACEHOLDER (Zenodo), FUNDING_PLACEHOLDER, CRediT
author-contribution placeholders.

## Verdict
**MINOR-only.** No FATAL/MAJOR/MODERATE issues; one MINOR, now fixed. The A10
softening revision landed correctly; the manuscript is sound and reproducible.
This counts as the **first** of the two consecutive MINOR-only cycles toward the
J.5 exit on the A10 manuscript. R25 is required as the second clean cycle.
