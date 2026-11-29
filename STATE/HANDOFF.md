# HANDOFF (updated 2026-11-29)
## Done
- C.1 init; D.1-D.6 journal selection: Frontiers in Plant Science, Sec. Plant Breeding (Q1, JIF 5.9, median sub->acc 50 d journal-wide / 54 d section). Files in journal_selection/.
- E.1 search log started (literature/search_log.csv); E.2-E.3 16 candidates + kill test -> topic C1 (literature/candidates.md).
- Reference verification script (scripts/verify_refs.py) with seed list manuscript/references/refs_seed.tsv (36/47 verified; fix list below).
## Running
- nothing
## Next three actions
1. (done) refs fixed, 59/59 verified.
2. (done) E.4 matrix + E.5 novelty map.
3. E.5 novelty map; E.6 benchmark reference set (15-25 FPS Plant Breeding GP papers, full text via Europe PMC).
## Known problems
- Tag push refused (HTTP 403 from git proxy): milestone tags mirrored in STATE/milestones.md.
- Crossref rate-limits 'sample' queries (429): use rows= paging. frontiersin.org scraping ~1 page/s with 6 threads.
- No R in the container: R .RData files read with pyreadr.
## HUMAN BLOCKERS
- none
