# HANDOFF (updated 2026-11-30)
## Done
- Journal Frontiers in Plant Science; topic R1 (R-protein predictor re-evaluation); preregistration + deviations; all development runs (E1-E3); single logged release run (E1 locked/PRGdb, E2 locked, E3 locked, E4 Arabidopsis) — results/test_access_log.csv (2 accesses).
- results/statistics.json (scripts/compute_statistics.py), tables/ (make_tables.py), figures/ (make_figures.py), supplementary/.
- Manuscript: manuscript/manuscript_src.md (placeholders) -> scripts/render_manuscript.py -> manuscript.md -> scripts/build_docx.py -> Final_Manuscript.docx (+PDF via soffice). check_numbers PASS, style_lint PASS. 50 verified references (scripts/build_references.py).
## Key results
- PRGminer calls 67/68 developmental receptors R (4.4% generic); PRGdb external 38/64; Arabidopsis 1,855/28,880 calls, 705/729 receptor-architecture proteins called, 62% of calls non-receptor.
- Architecture-matched immune vs developmental: all methods <=0.53 AUROC (E2, cluster30); E3 trained: best ~0.67 (length/ESM2-35M/BLAST), only BLAST CI excludes 0.5.
## Next three actions
1. Review rounds R0-R13 (Part J) with fresh subagents; write REVIEW/review_Rnn.md + REVIEW/issues.csv.
2. Author fixes (tables with human-readable labels; Table 1 width), response_Rnn.md; verifier subagent closes issues.
3. Benchmark gate v2 with fresh-subagent scoring of the manuscript.
## Known problems
- Tag push 403 (milestones in STATE/milestones.md). Background jobs die on worker restart; rerun with DONE markers.
## HUMAN BLOCKERS
- none
