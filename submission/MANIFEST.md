# File Manifest — Target_Journal_Submission

Target: Frontiers in Plant Science, Section Plant Bioinformatics (Original Research).

- journal_selection/ — selected_journal.md, journal_comparison.md, journal_verification.md, author_guidelines.md, timeline_samples/
- manuscript/ — Final_Manuscript.docx, Final_Manuscript.pdf, cover_letter.docx, cover_letter_rendered.md, AUTHOR_VERIFICATION_CHECKLIST.md, manuscript_rendered.md
- code/ — src/, experiments/, tests/, scripts/, run_all.py, requirements.txt, README.md (CPU-only; run_all.py reproduces every result/table/figure; quick mode exercises all code paths)
- results/ — raw_results_v2.csv, statistics_v2.json, secondary_metrics.json, test_access_log.csv, release_v2/
- figures/ — fig1_design.png … fig6_arabidopsis.png
- tables/ — Table 1–5 generators/outputs
- supplementary/ — tableS1_grids.csv, tableS2_bootstrap.csv, tableS3_e3_locked.csv, tableS4_fps_predictor_audit.csv, tableS4_fps_reference_set.csv, tableS5_secondary_metrics.csv
- data/ — DATASETS.md, checksums_rprot.sha256
- REVIEW/ — review_R*.md, response_R*.md, issues*.csv, real_reviewer_patterns.md, final_audit.md, rejection_risk.md

## HUMAN BLOCKERS (must be completed by authors before submission)
- Author names, affiliations, corresponding-author email (front-matter placeholders).
- Repository URL + Zenodo DOI (Data Availability Statement).
- Funding statement.
- PRGdb reuse-licence confirmation (flagged in data/DATASETS.md).
- Cover-letter date and three suggested reviewers.

## Integrity
- Every number in the manuscript is read by scripts/check_numbers.py from a committed results file (PASS: 40 numbers, 0 untraceable).
- Generative AI use disclosed (Methods + Generative AI statement): Claude (Anthropic) via Claude Code, Opus-family models; authors verified all content.
