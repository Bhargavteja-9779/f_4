# Verification of journal metrics (D.5) — accessed 2026-11-29

| metric | value | source | access date | how verified |
|---|---|---|---|---|
| JIF 2025 and JIF-rank quartile, all Frontiers journals | journal_selection/frontiers_jif2025_table.csv | https://www.frontiersin.org/about/impact (HTML archived: journal_selection/sources/frontiers_impact_page_2026-11-29.html) | 2026-11-29 | parsed by script; publisher-reported, based on Clarivate JCR 2026 release |
| Front. Plant Sci. JIF 5.9, Q1, rank 33/273 Plant Sciences | 5.9 / Q1 | third-party JCR mirrors: https://manusights.com/blog/frontiers-in-plant-science-impact-factor ; https://impactfactorforjournal.com/frontiers-in-plant-science-impact-factor/ | 2026-11-29 | web search; agrees with publisher table. Clarivate itself not accessible (login). |
| JCR 2026 release date | 17 June 2026 | https://www.aap.com.au/aapreleases/cision20260617ae85359/ (Clarivate press release) | 2026-11-29 | web search |
| Suppression / on-hold status | none found for Frontiers journals | Clarivate title-suppression help page and Retraction Watch coverage (searched 2026-11-29); all candidate journals have a 2025 JIF in the 2026 table, which suppressed titles would lack | 2026-11-29 | web search; human to confirm in Web of Science Master Journal List |
| Received/Accepted/Published dates | journal_selection/timeline_samples/*.csv | frontiersin.org article pages (Summary__dates block), DOIs sampled from Crossref by ISSN and publication-date window | 2026-11-29 | scripts/sample_timelines.py; statistics by scripts/timeline_stats.py -> timeline_stats.json |
| Author guidelines, APC, sections | author_guidelines.md | URLs listed there | 2026-11-29 | page fetch |
Sampling detail: Crossref returned up to 400 DOIs per journal (1000 for section samples) in the date window; order shuffled with seed 0; pages screened in order until 60 Original Research articles (50 for section samples) with both Received and Accepted dates were found. Non-Original-Research types were skipped.
