# File Manifest — Target_Journal_Submission

Target: Frontiers in Plant Science, Section Plant Bioinformatics (Original Research).
Manuscript title: "Resistance-protein predictors flag receptor architecture, not immune function".

- journal_selection/ — selected_journal.md, journal_comparison.md, journal_verification.md, author_guidelines.md, timeline_samples/
- manuscript/ — Final_Manuscript.docx, Final_Manuscript.pdf, cover_letter.docx, cover_letter_rendered.md, AUTHOR_VERIFICATION_CHECKLIST.md, manuscript_rendered.md
- PREREGISTRATION.md — hypotheses, splits, metrics and decision rules fixed before results; amendments A1–A11 each dated, with git-verified prereg-before-results ordering for A9/A10/A11
- code/ — src/, experiments/, tests/, scripts/, run_all.py, requirements.txt, README.md (CPU-only; run_all.py reproduces every result/table/figure incl. E5 ablation and the A11 locked-sensitivity analysis)
- results/ — raw_results_v2.csv, statistics_v2.json, secondary_metrics.json, e5_ablation.json, fps_audit_summary.json, sensitivity_locked.json, test_access_log.csv, release_v2/
- figures/ — fig1_design … fig8_region_ablation (png+tiff)
- tables/ — Table 1–5
- supplementary/ — tableS1_grids, S2_bootstrap, S3_e3_locked, S4_fps_predictor_audit, S5_secondary_metrics, S6_locked_sensitivity, plus fps_audit_reference_set (bibliographic provenance for the S4 audit)
- data/ — DATASETS.md, LEAKAGE_AUDIT.md, checksums_rprot.sha256
- REVIEW/ — review_R*.md (through R31), response_R*.md, issues*.csv, real_reviewer_patterns.md, final_audit.md, rejection_risk.md, FINAL_DECISION.md

## Experiments
E1 released PRGminer calls; E2 R-vs-generic (architecture + length baselines); E3 within-LRR immune-vs-developmental (not separable after Holm); E4 Arabidopsis proteome; external PRGdb 5.0 (<40% identity); E5 causal domain-ablation (prereg A9: kinase necessary for RLK calls, NB-ARC NOT necessary for NLR calls — primary arm null, honestly reported) with the A10 LRR/region extension; A11 pre-registered sensitivity analysis showing the two primary results are robust to excluding the 2,008 first-version locked-test proteins.

## HUMAN BLOCKERS (authors must complete before submission)
Author names/affiliations/corresponding-author; repository URL + Zenodo DOI; funding; PRGdb 5.0 reuse-licence confirmation; cover-letter date + three suggested reviewers.

## Integrity
Every manuscript number is read by scripts/check_numbers.py from a committed results file (PASS: 43 numbers, 0 untraceable). style_lint PASS; verify_state OK. Generative-AI use disclosed (Claude via Claude Code; authors verified all content). E5/A10/A11 pre-registered before running — git-verified. J.5 exit re-earned: two consecutive MINOR-only independent review cycles (R30, R31).
