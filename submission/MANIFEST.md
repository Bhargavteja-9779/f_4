# File Manifest — Target_Journal_Submission

Target: Frontiers in Plant Science, Section Plant Bioinformatics (Original Research).

- journal_selection/ — selected_journal.md, journal_comparison.md, journal_verification.md, author_guidelines.md, timeline_samples/
- manuscript/ — Final_Manuscript.docx, Final_Manuscript.pdf, cover_letter.docx, cover_letter_rendered.md, AUTHOR_VERIFICATION_CHECKLIST.md, manuscript_rendered.md
- code/ — src/, experiments/, tests/, scripts/, run_all.py, requirements.txt, README.md (CPU-only; run_all.py reproduces every result/table/figure incl. E5)
- results/ — raw_results_v2.csv, statistics_v2.json, secondary_metrics.json, e5_ablation.json, test_access_log.csv, release_v2/
- figures/ — fig1_design … fig7_ablation (png+tiff)
- tables/ — Table 1–5
- supplementary/ — tableS1_grids, S2_bootstrap, S3_e3_locked, S4_fps_predictor_audit, S4_fps_reference_set, S5_secondary_metrics
- data/ — DATASETS.md, checksums_rprot.sha256
- REVIEW/ — review_R*.md (through R22), response_R*.md, issues*.csv, real_reviewer_patterns.md, final_audit.md, rejection_risk.md, FINAL_DECISION.md

## Experiments
E1 released PRGminer calls; E2 R-vs-generic (architecture+length); E3 within-LRR immune-vs-developmental (not separable after Holm); E4 Arabidopsis proteome; external PRGdb5; E5 causal domain-ablation (prereg A9; kinase necessary for RLK calls, NB-ARC not necessary for NLR calls).

## HUMAN BLOCKERS (authors must complete before submission)
Author names/affiliations/corresponding-author; repository URL + Zenodo DOI; funding; PRGdb 5.0 reuse-licence confirmation; cover-letter date + three suggested reviewers.

## Integrity
Every manuscript number read by scripts/check_numbers.py from a committed results file (PASS: 44 numbers, 0 untraceable). Generative-AI use disclosed (Claude via Claude Code; authors verified all content). E5 pre-registered (amendment A9) before running — git-verified.
