# Branch survey (session 10, 2026-12-03)
| branch | last commit | session_seq | completed_steps |
|---|---|---|---|
| claude/compassionate-tesla-kwwrmo | 2026-12-03 06:56 | 9 | 21 |
| claude/inspiring-mendel-g323f2 | 2026-12-03 06:15 | 8 | 21 |
| claude/upbeat-allen-bmwqow | 2026-12-02 20:55 | 7 | 21 |
| claude/admiring-wright-yprb6r | 2026-12-02 15:13 | 6 | 21 |
| claude/intelligent-euler-lvfov7 | 2026-12-02 09:11 | 2 | 21 |
| claude/kind-euler-owjek1 | 2026-12-02 08:15 | 5 | 15 |
| claude/lucid-bell-ie00sm | 2026-12-02 05:12 | 4 | 15 |
| claude/wonderful-brahmagupta-lcob2c | 2026-12-01 22:04 | 2 | 15 |
| pnbt/festive-feynman-mv8x2p | 2026-11-30 18:01 | 1 | 15 |
Chosen: claude/compassionate-tesla-kwwrmo (contains every other branch; 0 unmerged commits elsewhere). ff-merged into claude/hopeful-brahmagupta-3ulxjt.

## Session 11 (2026-12-03) C.0
Best: origin/claude/hopeful-brahmagupta-3ulxjt (seq 10, 21 completed steps) -> ff-merged.
Unmerged: origin/claude/upbeat-allen-bmwqow (parallel session 8b, 9 commits). Merged by hand: kept session-10 line for state/scripts/stats/checkpoints/supp numbering (S7 descriptives, S8 running cost); ported 8b's text fixes R09-3 (Arabidopsis proteomes), R09-4 (FRONTMATTER_COUNTS), R09-6 (preprint tags, references), R09-7, A10 contamination limitation sentence (R07-1), SVM subsample caveat (R07-4/R06-8); kept cached esm150m.npz. Dropped 8b's duplicate S8_descriptives/S9_timing/S9b and S10 (ESM150/650 go to Table 4/S6 per NEXT). 8b's Discussion cost sentence NOT ported (relied on load-contaminated ESM throughput; re-measure first).

# Branch survey (session 12, 2026-12-03T10:46Z)
Most advanced: claude/admiring-allen-x761aa (session 11, 21 steps, updated 10:40Z); every other branch has 0 commits not in it. Fast-forwarded into claude/inspiring-mendel-g323f2.

# Branch survey (session 16, 2026-12-03)
Most advanced: claude/admiring-allen-x761aa (session 15, 22 steps, 19:18Z); all others contained in it. Merged into claude/inspiring-mendel-g323f2 (only conflict: two stale local rf checkpoint files from session 12, deleted upstream after E3 completed -> took deletion). Tree identical to session 15.
