# Response to Reviewer R15 (independent clean-check) — cycle 2/3

Recommendation received: MINOR REVISION (FATAL 0, MAJOR 0, MODERATE 4, MINOR 4). R15 independently re-verified every headline number, the retrain jackknife, the external-set reproducibility fix, permutation counts and Wilson CIs. All eight items actioned below.

## MODERATE
- **R15-1 (orphan tableS1_hyperparameters.csv).** FIXED. Deleted. It was a v1 artefact no script writes, with "chosen" configs outside the pre-registered four-config grid and a DPC-CNN row for a dropped method. Methods references Supplementary Table S1 = tableS1_grids.csv (the pre-registered grids), which make_tables.py generates.
- **R15-2 (null untuned while observed tuned).** FIXED (disclosure). Methods now states that the observed AUROC uses the full nested tuning whereas each permutation refits only the first grid configuration, so the learned methods' p-values are if anything anti-conservative and their null 95th percentiles slightly understated — making their failure to clear the null a conservative conclusion; BLAST, the Pfam rule and length are untuned on both sides and compared to a fully matched null (so BLAST p_holm=0.003 is unaffected). A tuned-null rerun is the fuller fix but the direction of bias favours the thesis.
- **R15-3 (pre-registered secondary metrics not reported).** FIXED. scripts/secondary_metrics.py computes, from the frozen seed-0 cluster-disjoint predictions, MCC, sensitivity, specificity, AUPRC, Brier and ECE for the R-versus-generic task (Supplementary Table S5; results/secondary_metrics.json) and the RQ5 implied precision (genome-scan PPV at 1/5/10% prevalence), now summarised in Results. Pre-registration amendment A8 reconciles A1.8 and justifies the two descoped items (60% external bin — single logged access; Newcombe — Wilson used throughout).
- **R15-4 (only PRGminer run as released; "predictors" over-broad).** FIXED (disclosure). Added limitation 10: only PRGminer was run as distributed; prPred, prPred-DRLF, the pairwise-energy stacking model and PlantDRPpred are represented by retrained feature-family models, so the developmental-receptor demonstration is direct for PRGminer and inferred for the rest. (Running the other released tools is noted as follow-up; their public weights/encodings are not all readily runnable CPU-only.)

## MINOR
- **R15-5 (blanket 0.99/0.96 overshoot the random forest).** FIXED. Now "at least 0.989 (the random forest; the others higher)" and "at 0.957 or above" via f3 placeholders.
- **R15-6 (null q95 range 0.73–0.79 omits length 0.71).** FIXED. Range now reads from length_lr (0.71) to ESM2-8M (0.79).
- **R15-7 (random block kept rescore jackknife).** FIXED. e3_jackknife_retrain.py now strips the stale in-run jackknife keys from the random block; only the cluster-disjoint block carries the retrain jackknife (loo_retrain). Re-run; verified.
- **R15-8 (unfilled placeholders).** HUMAN BLOCKER. Authors, affiliation, correspondence, funding, repository URL and DOI are completed at submission/acceptance (STATE/HANDOFF.md).

All checks after revision: render 109/109 placeholders, CHECK_NUMBERS PASS, STYLE_LINT PASS; DOCX 5,313 words; PDF rebuilt.
