# Author verification checklist (must be completed by the human authors before submission)
The human authors are fully accountable for this manuscript. Each item must be checked personally.
1. Re-run `make setup && make data && make test && python run_all.py --mode quick` and confirm the tables/figures regenerate (`make tables figures`) and match the manuscript.
2. Read the whole manuscript and confirm every scientific claim is supported by results/statistics.json and the figures; confirm the conclusions are ones you endorse.
3. Open every reference (manuscript/references/references.md; verification in manuscript/references/verification.csv and manual_verification.csv) and confirm it supports the sentence where it is cited. In particular: Holm 1979 and Pedregosa 2011 have no DOI.
4. Confirm the Frontiers in Plant Science reference style (Harvard author-year) on the journal help-centre page; confirm the section choice (Plant Bioinformatics or Plant Pathogen Interactions) and article type (Original Research) in the submission system.
5. Confirm the JCR 2025 quartile/JIF of Frontiers in Plant Science in Clarivate JCR (journal_selection/journal_verification.md uses the publisher table and third-party mirrors).
6. Confirm the licence/terms of PRGdb 4.0 data reuse (no explicit licence found); UniProt, QuickGO, RefPlantNLR are CC BY 4.0; PRGminer is GPL-3.0 and is not redistributed.
7. Confirm that criticising a published tool (PRGminer) is presented fairly; consider contacting the PRGminer authors before submission and offering them the benchmark.
8. Fill author names, affiliations, ORCIDs, corresponding author, CRediT roles, funding, and conflict-of-interest statements.
9. Confirm the generative-AI statement (tool, version, use) is accurate and complete under Frontiers policy; decide whether to upload prompts/logs as supplementary material.
10. Archive the repository on Zenodo and insert the DOI in the Data Availability Statement.
11. Check that no sibling project (f_1, f_2, f_3) submits overlapping work; this manuscript must not be submitted simultaneously elsewhere.
12. Check patents/prior art not searchable by script (e.g. Google Patents) for R-gene prediction benchmarks.
13. Suggested reviewers in the cover letter must be filled by the authors with no conflicts of interest.
14. Read the 200-word scope statement and the cover letter for accuracy.
15. Optional: request DREM model weights from its corresponding author (Ercolano MR) so the second recent tool can be audited.
16. (v2) Confirm the corrected protein labels on a sample against UniProt (XA21 immune; ZAR1 kinase Q9ZU46, TMM Q9SSD1 and ERECTA Q42371 in the dual-function or developmental class; BRI1/CLV1 developmental).
17. (v2) PRGdb 5.0 data reuse terms (prgdb.org) and the DREM model licence (figshare, GPL-3.0; weights by request) — confirm before citing as auditable.
18. (v2) Confirm the Supplementary audit file benchmark/rubric_scores.csv is included as supplementary material and its method described.
19. (R10-11) Generative-AI statement: Frontiers asks for the name, version and model of the AI tool. Insert the exact Claude model names/versions used (recorded in the Claude Code session records, not in this repository) in place of "Opus-family models as served during November and December 2026".
20. (session 16) Second author's name, CRediT roles and corresponding e-mail (AUTHOR_2, CORRESPONDING_EMAIL_PLACEHOLDER) still to be filled in; cover letter date and suggested reviewers too. Frontiers may query "code available on request" at technical check (its policy prefers public deposition).
