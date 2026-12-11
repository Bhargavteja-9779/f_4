# Review R25 — independent adversarial full-manuscript pass (A10 manuscript)

**Provenance:** Conducted by an independent reviewer subagent (fresh context, no
prior review state), task id `a30c094ae10b2d1bb`, 2026-12-11. The subagent ran
`check_numbers.py` and `style_lint.py` itself and hand-verified every headline
number against the committed results files (explicitly noting that
`check_numbers` uses weak substring matching, so it re-derived numbers by hand).

This review **broke the MINOR-only streak**: it found one MAJOR and two MODERATE
issues (all revision-level, none fabrication; every headline number traced and
reproduced). R24's clean cycle therefore no longer counts toward the J.5 pair.
All issues below were fixed; two new consecutive MINOR-only cycles are now
required.

## Automated gates (reviewer re-ran)
- `check_numbers.py`: **PASS** ("typed numbers: 44; not traceable: []").
- `style_lint.py`: **PASS** ("significant" 0; 209 sentences, mean 34.8, SD 20.8).

## Findings and fixes

### MAJOR — audit sample mischaracterised as "sequence-based predictors" (FIXED)
The manuscript audited 16 recent Frontiers in Plant Science articles and
described them as ones "that present sequence-based predictors," leaning on
"none used negatives that share domains with the positives" in Intro, Discussion
and Data Availability. But the supplementary set (`tableS4_fps_*.csv`) is a
citation-ranked, heterogeneous sample: RNA–RNA interaction, miRNA targeting, DNA
6mA, enhancer ID, expression prediction, GRN inference, knowledge-graph
prioritisation, methylation staging, two pan-NLRome atlases, a secretome
workflow. For 10 of 16 the `hard_negatives` column is "NA" because the task has
no positive/negative design at all, and for 7 of 16 `homology_controlled_split`
is "NA". The literal control-usage statement survives, but "sequence-based
predictors" and the field-practice inference overclaimed the sample.
**Fix:** re-scoped the claim to exactly what the audit supports, with counts now
drawn from a machine-generated file (`results/fps_audit_summary.json` via
`scripts/audit_summary.py`): "{{16}} recent … Original Research articles that
apply machine learning to plant molecular sequences … heterogeneous (binary
classifiers, ranking and link-prediction models, annotation atlases) … among the
{{9}} that evaluated on a held-out split, none used identity-clustered splits …
among the {{6}} that trained against a defined negative set, none used negatives
that share domain architecture with the positives." Discussion sentence likewise
narrowed to "the audited … articles that posed a comparable sequence-classification
task." (manuscript Intro + Discussion; counts 16/9/6, with 0 identity-clustered
and 0 domain-sharing, computed from the CSV.)

### MODERATE — abstract causal headline led with the underpowered secondary arm (FIXED)
The pre-registration set NLRs as the primary causal-ablation arm; that arm was
NOT supported (NB-ARC scramble flipped 0.2%). The abstract opened "A causal
ablation agreed: scrambling the kinase domain flipped about 30% …", privileging
the n=41 secondary arm.
**Fix:** abstract now leads with the null primary arm and drops "agreed":
"Causal ablations fit this: scrambling the class-defining NB-ARC domain left the
primary NLR set unchanged (primary arm; not necessary for the call), while
scrambling the kinase domain flipped about 30% of receptor-kinase calls
(secondary arm, n = 41) …". Abstract re-trimmed to 347/350 words.

### MODERATE — cited supplementary-table content was absent (FIXED)
(a) Lines citing "Supplementary Table S5" for implied genome-scan precision at
1/5/10% prevalence pointed to a table that held only the 7-method secondary
metrics (the precision values lived only in `results/secondary_metrics.json`).
**Fix:** `scripts/secondary_metrics.py` now appends three labelled
implied-precision rows (0.727 / 0.933 / 0.967 at the ESM2-35M operating point) to
`tableS5_secondary_metrics.csv`.
(b) The Table 5 caption promised a "released PRGminer call rate" that the table
did not contain. **Fix:** `scripts/make_tables.py` now adds a "PRGminer
(released, call rate)" row (0.783, n=23) to `table5_release.csv`.

### MINOR — Arabidopsis fraction attached to the wrong denominator (FIXED)
"about 86% … from Arabidopsis thaliana" for the developmental+matched-immune LRR
set: recomputed combined set is 70/85 = 82.4% (86% is the developmental subset
alone, 51/59). **Fix:** value now rendered from
`results/secondary_metrics.json` `within_arch_taxonomy.frac_arabidopsis` → "about
82%".

### MINOR — "accessed once" vs an access counter of 3 (NO CHANGE NEEDED)
The access log records a first-version PRGdb external access, the v2 PRGdb5
external access, and two E5 ablation runs on benchmark positives (not held-out).
The manuscript scopes its claim to "the v2 external set … evaluated once," which
is accurate; the reviewer agreed the v1/v2 framing reconciles it. Left as-is.

### MINOR — external-set pretraining leakage not explicitly addressed (NO CHANGE NEEDED)
Limitation 4 discloses ESM2 was pretrained on UniRef including most benchmark
proteins; the external generalisation claim is architecture detection (achievable
without learning, as NLR-Annotator shows), and the manuscript already frames it
that way. Judged adequately disclosed.

### MINOR — "causal" terminology (NO CHANGE NEEDED)
Scoped throughout to the frozen model's decision function (input-ablation
attribution), not biological causation; Methods and Results state this. Acceptable.

## Verdict
**MAJOR** (most severe), plus two MODERATE and the MINORs above. All revision-level;
no fabricated or untraceable numbers. **All MAJOR/MODERATE/numeric issues fixed**;
gates re-pass (check_numbers, style_lint, render 149/149); abstract 347/350;
main text 6,752; DOCX/PDF rebuilt. Clean-cycle counter reset to 0 — two new
consecutive MINOR-only cycles required (R26, R27).
