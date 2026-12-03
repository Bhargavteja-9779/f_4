# Verification cycle 4 (independent)

Scope: claimed fixes for review rounds R06 (compute), R07 (competitor), R09 (writing),
plus pre-registered amendment A10. Verifier did not write the manuscript. Author may not
close their own issues; verdicts below are independent, checked against
`results/statistics_v2.json`, `results/audit/*.json`, `results/runs_v2/`, the rendered
`manuscript/manuscript.md`, and the supplementary CSVs.

## Automated checks (read-only)

- `python scripts/check_numbers.py` -> `typed numbers: 49; not traceable: []` -> **PASS**
- `python scripts/style_lint.py` -> `'significant' occurrences: 0`; `sentences=250 mean_len=35.7 sd=22.6` -> **PASS**
- `python scripts/verify_state.py` -> `verify_state: OK`
- `[[MISSING]]` tokens in `manuscript/manuscript.md`: **0** (none found).

## Verdict counts

- closed: 24
- partially_addressed: 7
- still_open: 2
- human_required: 1
- justified: 0
- Total rows: 34 (R06 x8, R07 x12, R09 x11, A10 x3)

## A10 key checks (all pass)

**A10-1 / R07-2 (larger ESM2).** `results/runs_v2/E3/esm150m_lr/results.json` and
`esm650m_lr/results.json` exist. Both fail cluster-disjoint: ESM2-150M cluster30
p_perm_seed0=0.169, ESM2-650M p_perm_seed0=0.696. They are in a SEPARATE Holm family:
`statistics_v2.json["E3_big"].holm_family_size = 4`, `n_pass = 0`. The main E3 family is
unchanged: `statistics_v2.json["E3"].holm_family_size = 12` with 6 methods
(esm35m, svm_cksaap, blast_nn, length_lr, rf_aacdpc, esm8m) x 2 protocols. The larger
models were NOT folded into the main family. Supplementary Table S10
(`tableS10_e3_larger_esm.csv`) exists and matches Results line 93
("ESM2-150M 0.73, p 0.17; ESM2-650M 0.62, p 0.70").

**A10-2 / R07-1 (N_dev_near contamination).** `results/audit/ndev_near.json`: 12 near
pairs removed (n_near=12 of n_dev=69); PRGminer calls 56/57 on the far set
(E1_ndev_far called_R=56, n=57); crop developmental share 16-29%
(E5_dev_share_far_crop_range [0.157, 0.287]); E3 BLAST strengthens to 0.92
(E3_ndevfar blast_nn obs_seed0=0.9206). Discussion line 121 text matches every number.

**A10-3 / R07-5 (E6 encoding).** `results/audit/e6_encoding.json`:
frac_identical_encoding=0.0093 (~1%), median_l1=0.52. Methods line 65 states PRGminer's
DPC is non-overlapping (str.count), the overlapping-dipeptide-preserving shuffle does not
hold it exactly, ~1% keep identical encoding, and exact invariance was unattainable;
reported descriptively rather than as the failed strict test. Confirmed.

## Other key numeric confirmations

- R06-1 timing: Supp S9 + `timing.json`. PRGminer ms_per_1000 range [6191, 11879] ->
  "6.19-11.88 s per 1,000 proteins" (line 119). Parameters table present.
- R07-6 / R06-5 (E6 domain deletion): `statistics_v2.json["E6"].del_domain_vs_control_wilcoxon_p
  = 1.319e-14` (text: p<0.001); means 0.981 (deldom) vs 0.933 (delctrl) from 0.991 match
  `E6_ctl`; control is NLR-dominated (n_ctl=414, n_nlr=409, n_ndev=1), disclosed at line 113.
- R09-1 abstract: 348 words (<=350). R09-2: E3 Holm family stated as "12" at Methods:57,
  Results:93, Table 4:317 (no residual "10"/"twelve" inconsistency).
- R09-5: S1-S9 first-cited in ascending order.

## NEW problems found

1. **ESM2-35M proteome-time figure in the brief does not match the manuscript, but the
   manuscript matches its data file.** My verification brief said "ESM2-35M ~258 h for the
   largest proteome." The manuscript (line 119) says "about 7 h," and that is what
   `timing.json` supports: 55,836 soybean proteins / 2.1 seq/s = 7.4 h. "258 h" appears
   nowhere in the manuscript or `timing.json`. This is a brief/manuscript mismatch, not a
   manuscript error -- the manuscript is internally consistent with its file.

2. **Raw Python list printed in the manuscript (cosmetic, line 119).** The number-insertion
   produced `PRGminer [6.191225438179224, 11.879520171948068] s per 1,000 proteins` -- a
   bare list with full float precision instead of a formatted range like "6.2-11.9 s".
   Numerically correct (matches `timing.json`) but would not survive copy-editing.

3. **Supplementary Table S10 cited out of numerical order.** S10 is first cited at line 93,
   before S9 is first cited at line 119. R09-5 as scoped (S1-S9) is satisfied, but the new
   A10 table breaks strict numerical citation order (S10 before S9).

## Items not fully closed

- R06-3 (partially): E6 reframed as confirmatory/secondary throughout, but Discussion
  line 117 still calls the perturbation result "causal rather than correlational."
- R06-7 (partially): hardware and per-method timing (S9) reported, but no aggregate
  CPU-hours or energy budget.
- R07-3 (partially): A7 non-blindness and the collapse to 0.61 are disclosed, but the one
  affirmative E3 result still rests on the post-hoc A7 criterion.
- R07-4 (partially): SVM subsample handicap disclosed at the result, not re-run like-for-like.
- R07-7 (partially): body concedes PRGminer's R-call is on-spec by architecture, but the
  Title still reads "flag developmental receptors as plant immune receptors."
- R07-12 (partially): Methods says "a single logged access," while `test_access_log.csv`
  records two access events (v1 commit 30f680a touched the PRGdb external set + Arabidopsis
  proteome; v2 the A4 external). The v1 abandoned external touch is not explicitly reconciled.
- R09-6 (partially): Paul et al. 2026 empty journal field is fixed (now bioRxiv preprint +
  DOI); Holm (1979) and Pedregosa (2011) remain URL-only, which is justified (no DOI exists).
- R09-8 (still_open): Smith et al. 2025 (Resistify, a classifier tool) is still grouped with
  the genome-wide NLR catalogues at Introduction line 21.
- R09-9 (still_open): Figure 8 caption still hides outliers, removing the visible max-0.086
  dipeptide-shuffle change the text relies on.
- R09-10 (human_required): Figure 5 was regenerated, but legend/annotation crowding cannot
  be judged from the PNG; needs a human to view the rendered figure.
