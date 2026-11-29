# HANDOFF (updated 2026-11-29)
## Done
- C.1 init; D.1-D.6 journal selection: Frontiers in Plant Science, Sec. Plant Breeding (Q1, JIF 5.9, median sub->acc 50 d journal-wide / 54 d section). Files in journal_selection/.
- E.1 search log started (literature/search_log.csv); E.2-E.3 16 candidates + kill test -> topic C1 (literature/candidates.md).
- Reference verification script (scripts/verify_refs.py) with seed list manuscript/references/refs_seed.tsv (36/47 verified; fix list below).
## Running
- nothing
## Next three actions
1. Fix refs_seed.tsv: lorenz2015 -> 10.2135/cropsci2014.12.0827, montesinos2021 -> 10.1186/s12864-020-07319-x, bernardo2007 -> 10.2135/cropsci2006.11.0690; find DOIs for Diers 2018 / Song 2017 SoyNAM papers; add DataCite check for arXiv DOIs (10.48550).
2. E.4: literature/matrix.csv with >=40 rows (read abstracts via Europe PMC/OpenAlex).
3. E.5 novelty map; E.6 benchmark reference set (15-25 FPS Plant Breeding GP papers, full text via Europe PMC).
## Known problems
- Tag push refused (HTTP 403 from git proxy): milestone tags mirrored in STATE/milestones.md.
- Crossref rate-limits 'sample' queries (429): use rows= paging. frontiersin.org scraping ~1 page/s with 6 threads.
- No R in the container: R .RData files read with pyreadr.
## HUMAN BLOCKERS
- none
