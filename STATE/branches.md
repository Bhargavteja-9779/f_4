# Branch survey (session 5, 2026-12-02)
| branch | last commit | session_seq | completed_steps | review_round | novelty_iter | updated_utc |
|---|---|---|---|---|---|---|
| claude/lucid-bell-ie00sm | 2026-12-02 05:12 | 4 | 15 | 5 | 1 | 2026-12-02T05:12 |
| claude/upbeat-allen-bmwqow | 2026-12-02 03:58 | 3 | 15 | 5 | 1 | 2026-12-02T03:58 |
| claude/wonderful-brahmagupta-lcob2c | 2026-12-01 22:04 | 2 | 15 | 5 | 1 | 2026-12-01T22:04 |
| claude/kind-euler-owjek1 | 2026-11-30 18:01 | 1 | 15 | 5 | 0 | 2026-11-30T11:41 |
| pnbt/festive-feynman-mv8x2p | 2026-11-30 18:01 | 1 | 15 | 5 | 0 | 2026-11-30T11:41 |

Choice: claude/lucid-bell-ie00sm (highest session_seq; all others are its ancestors). Fast-forwarded claude/kind-euler-owjek1 to it.

# Branch survey (session 6, 2026-12-02)
| branch | last commit | session_seq | completed_steps | review_round | novelty_iter | updated_utc |
|---|---|---|---|---|---|---|
| claude/intelligent-euler-lvfov7 | 2026-12-02 09:11 | 2 | 21 | 5 | 1 | 2026-12-02T08:58 |
| claude/kind-euler-owjek1 | 2026-12-02 08:15 | 5 | 15 | 5 | 1 | 2026-12-02T08:15 |
| claude/lucid-bell-ie00sm | 2026-12-02 05:12 | 4 | 15 | 5 | 1 | 2026-12-02T05:12 |
| claude/upbeat-allen-bmwqow | 2026-12-02 03:58 | 3 | 15 | 5 | 1 | 2026-12-02T03:58 |
| claude/wonderful-brahmagupta-lcob2c | 2026-12-01 22:04 | 2 | 15 | 5 | 1 | 2026-12-01T22:04 |

Two parallel session-2 lines diverged from base 631ac7c:
- **kind-euler** (via lucid-bell/upbeat-allen/wonderful-brahmagupta; all ancestors of kind-euler): the main line. 5 sessions, verifier cycles 2+3, reviews R02b/R04/R13, V2/V3 fixes, S-A8, E5 crop proteomes. Most review work; most conservative, best-reviewed manuscript.
- **intelligent-euler**: a parallel session-2 line that never saw the main line's A7 (crop E5) / A8. It redid E3 A6 (blast_nn/esm8m/esm35m numerically identical to the main line — independent reproduction), wrote responses R05/R11/R12, and added a NEW experiment: perturbation attribution of the released PRGminer (there "E5"/"A7").

Choice: **kind-euler-owjek1** as the base manuscript/state line (most completed review work, 5 sessions, verifier cycle 3). Merged into the push branch claude/admiring-wright-yprb6r. From intelligent-euler, imported additively (no conflict):
- responses R05/R11/R12 (did not exist on main line);
- its unique experiment as **E6 / Amendment A9** (src/rprot/e6.py, results/runs_v2/E6/), reported as secondary/exploratory-confirmatory (plan and code committed 3 min apart, so not independently time-separated — noted in PREREGISTRATION A9);
- its divergent manuscript_src.md / PREREGISTRATION / HANDOFF / responses archived under archive/intelligent-euler/ for provenance.
Its stronger "homology robustly separates immune/developmental receptors" reframing (commit 30e99ca) was NOT adopted: the main line already carries the same fold-count fix (885ec6d) and reports drop-dominant honestly with proper hedging after more review cycles. Merge of intelligent-euler used `-s ours` (its tree superseded); the kept items were cherry-copied as above.

# Branch survey (C.0), session 7, 2026-12-02
Most advanced: origin/claude/admiring-wright-yprb6r (session_seq 6, 21 completed steps; contains kind-euler, lucid-bell, intelligent-euler, upbeat-allen). Fast-forwarded into claude/upbeat-allen-bmwqow. No other unmerged work.
