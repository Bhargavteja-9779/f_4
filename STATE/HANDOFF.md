# HANDOFF (2026-12-03, session 17, branch claude/compassionate-tesla-kwwrmo)
## USER INSTRUCTION (standing, session 17): STOP reviews. Improve novelty: run new experiments (use full CPU), get strong results first, then write the paper.
- C.0: ff-merged claude/inspiring-mendel-g323f2 (session 16; contains all branches). Env has HF + BLAST.
- NEW experiment E7 (amendment A12, pre-registered before running; addendum post hoc for domain-resolved embeddings): identity-capped leave-one-out transfer of immune vs developmental function among 125 labelled receptor-kinase/RLP receptors (56 immune). Code: src/rprot/e7.py, src/rprot/e7_analysis.py; outputs results/runs_v2/E7/.
- Pilot (ESM2-8M, B=30): BLAST stratified AUROC 0.83 at cap 100, ~0.77 to cap 50, chance by 30-35%; ESM2-8M whole-sequence ~0.5 at all caps.
- RUNNING: logs/e7_prep.log (ESM2 35M/150M/650M embeddings), then scratchpad seg script -> logs/e7_seg.log (ecto/kinase embeddings). If killed, rerun: `PYTHONPATH=src python -m rprot.e7 esm35m esm150m esm650m seg_esm35m seg_esm650m` (cached per id; resumes).
- Then: `PYTHONPATH=src python -m rprot.e7_analysis cov50` and `... anycov`; segment analysis (to write).

# HANDOFF (2026-12-03, session 16 ENDED on user request: account limit; continue in new account)
- Branch: claude/inspiring-mendel-g323f2 (contains all other branches). Nothing running; nothing pending except HUMAN items (see milestone below).
- New session: run C.0 as usual; if the user supplies AUTHOR_2 name/CRediT/e-mail, cover-letter date, suggested reviewers or AI model versions, insert them in manuscript/manuscript_src.md + cover_letter.md, then render_manuscript -> check_numbers -> style_lint -> build_docx -> soffice PDF.

# HANDOFF (updated 2026-12-03, session 16, branch claude/inspiring-mendel-g323f2) — MILESTONE
## All FATAL and MAJOR review issues closed by independent verifiers (cycles 4c-4e). Benchmark gate v3 PASSED (fresh scorer, 39/55).
- Remaining before submission = HUMAN items only (AUTHOR_VERIFICATION_CHECKLIST.md): AUTHOR_2 name, CRediT roles, corresponding e-mail; cover-letter date; suggested reviewers; exact AI model versions (item 19); PRGdb reuse terms.
- Deferred per standing user instruction: 49 MODERATE and 28 MINOR open issues (REVIEW/issues.csv).
- Current deliverables: manuscript/Final_Manuscript.docx and .pdf (rebuilt this session), manuscript/cover_letter_rendered.md.
- Nothing is running.

# HANDOFF (updated 2026-12-03, session 16, branch claude/inspiring-mendel-g323f2)
## USER INSTRUCTION (standing): focus on FATAL/MAJOR issues; skip minor/moderate polish; use tokens wisely.
- C.0: merged claude/admiring-allen-x761aa (session 15; contains all branches). Tree = session 15. pip OK, verify_state OK.
- DONE (session 16): R08 full review + verifier 4c; author fixes for R08-6/7/8, R11-1 (retitle 2), R00-4, R02-1; amendment A11 run (no method above null); authors set per user (P N Bhargav Teja + AUTHOR_2 corresponding, VIT Vellore; no funding/COI; code on request); docx Table 7 fix; PDF rebuilt.
- RUNNING: verifier cycle 4d -> REVIEW/issues_verified_cycle4d.csv (rerun with same scope if missing).
- (earlier) one subagent doing (A) full R08 reproduction review in a clean clone -> REVIEW/review_R08.md + issues_R08.csv (R08-6+), and (B) verifier on R11-1, R00-4, R02-1, V2-6 -> REVIEW/issues_verified_cycle4c.csv. If the session dies before it writes output, rerun it with the same brief (see session 15 STOPPED note below).
- Then: python scripts/merge_issues.py; fix any new FATAL/MAJOR; benchmark gate re-run (H.2); rebuild figures + docx if text changes.

# HANDOFF (updated 2026-12-03, session 15 STOPPED on user request: account limit; continue in new account)
## STOPPED — nothing long-running pending; nothing lost
- The R08 full reproduction review + re-verify agent (Part B: R11-1 retitle, R00-4, R02-1, V2-6 -> REVIEW/issues_verified_cycle4c.csv) was stopped before writing output. Rerun it (brief: clean local clone of this branch, README only, quick mode, regeneration-chain diff; new issues R08-6+; then verify the 4 fixes). Then merge_issues.py, fix FATAL/MAJOR, benchmark gate (H.2).
- Env: needs personal env f_4 (HF + data hosts) only for ESM downloads; not needed for the remaining review steps.

# HANDOFF (updated 2026-12-03, session 15, branch claude/admiring-allen-x761aa)
## USER INSTRUCTION: focus on FATAL/MAJOR issues; skip minor/moderate polish; use tokens wisely.
- C.0: ff-merged claude/hopeful-brahmagupta-3ulxjt (session 14). Parallel line claude/upbeat-allen-bmwqow ("session 8b") had independently finished rf/A10 E3: results BIT-IDENTICAL to ours, so kept our line for all conflicts. Imported 8b's fresh AE review as REVIEW/review_R14.md + issues_R14.csv (ids renamed R10->R14; 3 MAJOR) and its R14-1/2/3 text fixes (headline-negative E3 sentence, conceptual-contribution sentence, hedge on recommendation). 8b's REVIEW/verification_cycle4.* kept for reference only (verified 8b text; not an issues_verified file).
- render 0 MISSING, check_numbers PASS, style_lint PASS. Figures/docx not rebuilt.
- Verifier cycle 4b (fresh subagent) -> REVIEW/issues_verified_cycle4b.csv: 21/26 FATAL/MAJOR closed (incl. FATAL V3-1/2/3, R14-1/2/3). Remaining author fixes applied (need re-verify): R11-1 retitled (DECISIONS.md), R00-4 (PRGminer release has no labelled test split), R02-1 (DREM/R-Predictor post-hoc scope statement), V2-6 (Data Availability wording). R10-5/R00-2 human_required (author placeholders).
- Verifier cosmetic notes (not done, minor): Fig 5 legend overlaps Length row; table4_e3.md prints 'nan'; Discussion:115 PRGminer score result not labelled exploratory.
## NEXT: see state.json next_action.

# HANDOFF (updated 2026-12-03, session 14 STOPPED on user request: account limit; continue in new account)
## USER INSTRUCTION: focus on FATAL/MAJOR issues; skip minor/moderate polish.
## Done in session 14 (branch claude/hopeful-brahmagupta-3ulxjt)
- C.0: ff-merged claude/compassionate-tesla-kwwrmo (session 13; contained all branches).
- Partial-R08 issues addressed (author mode, need verifier): R08-1 streamed+resumable downloads, PRGminer cloned even if a file fails; R08-2 README standalone BLAST all-vs-all command; R08-3 run_all --mode full now runs A10 (ESM150/650 E3 A6+S-A8, a10_contamination + ndevfar E3, a10_e6_encoding), leakage_audit, timing; R08-4 Methods/Results now state folds are stratified on permuted labels and the untuned null makes tuned-method p-values anti-conservative (BLAST/length unaffected); R08-5 e3v2 archives full null vectors; README documents shared RNG stream; scripts/archive_e3_nulls.py recovers nulls from committed checkpoints and checks committed summaries.
- rf_aacdpc A6: null recovered, resumed 1950->2000, summaries reproduced EXACTLY; null archived in results.json. rf dropdom + ESM150/650 not yet archived (rerun scripts/archive_e3_nulls.py; ~10 min for rf dropdom, ESM quick).
- R06-2: ESM throughput re-measured on idle CPU (8M 5.7, 35M 3.0, 150M 0.66, 650M 0.19 seq/s); Results sentence (soybean proteome: hours vs PRGminer minutes) + Table S8 rows.
- Chain: stats -> tables -> render (0 MISSING), check_numbers PASS, style_lint PASS. Figures/docx NOT rebuilt this session (run make_figures.py + build_docx.py).
## NEXT (major-first)
1. Full R08 reproduction review (fresh subagent; clean clone; README only; quick mode; regeneration diff) -> REVIEW/review_R08.md + issues_R08.csv (partial R08-1..5 already there) -> python scripts/merge_issues.py.
2. Verifier (fresh subagent) on open/partially_addressed FATAL and MAJOR issues only.
3. Benchmark gate re-run (H.2). Rebuild figures + docx.

# HANDOFF (updated 2026-12-03, session 13 STOPPED on user request: account limit; continue in new account)
## STOPPED
- Nothing long-running is pending: rf E3 is COMPLETE, A10 COMPLETE, full chain rendered (see Session 13 status below).
- R08 reproduction review was stopped mid-run; its PARTIAL draft is committed (REVIEW/review_R08.md, issues_R08.csv, marked partial). Rerun R08 to completion (fresh subagent, clean clone, README only, quick mode, regeneration diff), then merge its issues into issues.csv.
- Then: verifier on open/partial issues; benchmark gate re-run; ESM throughput re-measure on idle CPU (R06-2).
- Env: use personal env f_4 (HF + data hosts); `pip install -r requirements.txt`; verify_state.

# HANDOFF (updated 2026-12-03, session 13, branch claude/compassionate-tesla-kwwrmo)
## Session 13 status
- Session 9's worker restarted; C.0 merged claude/inspiring-mendel-g323f2 (session 12). Checkpoint resume confirmed deterministic (session-9 nulls = prefix of session 12's).
- DONE: rf_aacdpc E3 A6 + S-A8 COMPLETE (2000 perms, both protocols). rf cluster30 0.671 (p 0.32), random 0.822 (p 0.008, Holm 0.08); dropdom cluster30 0.456, random 0.744 (p 0.15).
- FIXED R10-4 (bug): compute_statistics_v2 globbed A10 models into the A7 family (16 tests). Now A7 family = 12, A10 = own family of 4. BLAST Holm p 0.006 (cluster30), 0.011 (random); only BLAST meets A7.
- Full chain re-run: stats -> secondary -> strata -> tables -> figures -> render (0 MISSING) -> check_numbers PASS -> style_lint PASS -> docx. Results text: rf added to the random-CV nominal sentence. 6 tests pass. verify_state OK.
- NOT re-run: scripts/e3_extra.py (needs data/interim/v2_allvsall.blastp.tsv, gitignored; regenerate with `PYTHONPATH=src python -c "from rprot import blast_prep; blast_prep.v2_allvsall()"` after `apt-get install -y ncbi-blast+`). Its outputs do not depend on rf; committed values stand.
## NEXT
1. R08 reproduction review (fresh subagent, clean clone; CPU free now). Apply R08 issues.
2. Verifier (fresh subagent) on all open/partially_addressed issues (R06/R07/R09/R10/A10, R10-4).
3. Benchmark gate re-run (H.2). R06-2 ESM throughput re-measure on idle CPU (scripts/timing.py).

# HANDOFF (updated 2026-12-03, session 12, branch claude/inspiring-mendel-g323f2)
## Session 12 status
- C.0: ff-merged claude/admiring-allen-x761aa (session 11; contains all branches). Already on env f_4 (HF OK). pip OK, verify_state OK.
- RUNNING (logs/*_s12.log; restart = commands 1, 2 and 4 of the session 8 section, all resume): rf_aacdpc E3 A6 + S-A8 (random protocol), autocommit_rf.sh (trailer = session 12).
- DONE: A10 item 1 (ESM2-150M/650M E3 + dropdom): no pass under cluster-disjoint; only 650M random nominal (p 0.018, Holm-A10 0.07). Written into Results, Table 4, S6. esm650m.npz committed. run_a10_esm.sh no longer needed.
- DONE: R10 Associate Editor review (Reject for Plant Breeding / Major in Plant Bioinformatics; 13 issues merged). Author fixes: R10-2/3 (E3 claims -> detection limits, refit-without-cluster in Abstract), R10-7 (E6 framing), R10-8 (two Arabidopsis proteomes explained), R10-10 (8-20% homolog base rate), R10-13 (Crossref check), R10-1 (section already Plant Bioinformatics; state.json fixed), R10-11 -> human checklist item 19. See REVIEW/response_R10.md. Open: R10-4 (recheck Holm family = 12 after rf), R10-6 wording check, R10-5 human placeholders.
- rf runs at ~30 s/perm while the ESM2-650M embedding competes for CPU; faster afterwards.
- When esm650m.npz exists: force-add it (`git add -f data/interim/features/esm650m.npz`) so it survives a session end, as session 8b did for esm150m.
- NEXT unchanged (session 8 NEXT below); R08 after E3 finishes (CPU).

# HANDOFF (updated 2026-12-03, session 11 STOPPED on user request: account limit; continue in new account)
## STOPPED — restart first (all resume from committed checkpoints; nothing lost)
- rf_aacdpc E3 A6: cluster30 2000/2000 DONE, random 325/2000. S-A8 dropdom: cluster30 2000/2000 DONE, random 500/2000.
- A10 ESM2-150M/650M: 150M embeddings cached (data/interim/features/esm150m.npz, committed); 650M embedding was in progress, no ESM E3 results yet. Needs Hugging Face: in a new account create personal env f_4 (hosts: huggingface.co, us.aws.cdn.hf.co, cdn-lfs.huggingface.co, cdn-lfs-us-1.hf.co, rest.uniprot.org, www.ebi.ac.uk, ftp.ebi.ac.uk, zenodo.org, api.crossref.org; setup script: `if [ -d f_4 ]; then (cd f_4 && pip install -q -r requirements.txt); fi`) and move the session onto it.
- Restart = the 4 commands in the session 8 section (new log names; update Claude-Session trailer in scripts/autocommit_rf.sh). Launch with `(cmd &)` from the shell.
- R08 reproduction review still to rerun (after E3 finishes). R06-2 Discussion cost sentence pending ESM throughput re-measure on idle CPU.
- NEXT unchanged (session 8 NEXT below).

# HANDOFF (updated 2026-12-03, session 11, branch claude/admiring-allen-x761aa)
## Session 11 status
- C.0: ff-merged claude/hopeful-brahmagupta-3ulxjt (session 10); hand-merged parallel session 8b (claude/upbeat-allen-bmwqow): ported R09-3/4/6/7, A10 contamination limitation (R07-1), SVM subsample caveat (R07-4/R06-8), cached esm150m.npz. Details in STATE/branches.md. 8b's Discussion cost sentence (R06-2) NOT ported: it used load-contaminated ESM throughput -> re-measure on idle CPU, then add.
- This account had no f_4 env -> created personal env **f_4** (HF + data hosts, setup script = pip install -r requirements.txt) and moved session onto it. HF reachable.
- pip OK, verify_state OK. RUNNING (logs/*_s11.log): rf_aacdpc E3 A6 (random protocol from 225/2000), S-A8 dropdom (random from 400/2000), run_a10_esm.sh (ESM2-150M/650M embeddings then E3), autocommit_rf.sh (trailer = session 11). Restart commands unchanged (session 8 section).
- R08 reproduction review deferred until E3 finishes (CPU is saturated: 4 cores).
- NEXT unchanged (session 8 NEXT below).

# HANDOFF (updated 2026-12-03, session 10 STOPPED on user request: account limit; continue in new account)
## STOPPED — restart first (all resume from committed checkpoints; nothing lost)
- rf_aacdpc E3 A6: cluster30 2000/2000 DONE, random 225/2000. S-A8 dropdom: cluster30 2000/2000 DONE, random 400/2000. ~25 perms / 2 min each when run in parallel -> ~2.5 h left for A6.
- A10 ESM2-150M/650M: 150M embeddings computed (gitignored, will recompute), 650M embedding was in progress; no ESM E3 results yet. Needs Hugging Face: move session onto saved env **f_4** (switch_environment network_only) — Default env blocks HF.
- R08 reproduction review (subagent) stopped before writing output (third time) -> rerun; consider running it only after E3 runs finish so it does not compete for CPU.
- Restart commands = the 4 commands in the session 8 section below (use new log names; update the Claude-Session trailer in scripts/autocommit_rf.sh). Note: the 15-min autocommit commits checkpoint progress; a Stop hook also asks for commits each turn.
- NEXT unchanged (session 8 NEXT below).

# HANDOFF (updated 2026-12-03, session 9, branch claude/compassionate-tesla-kwwrmo)
## Session 9 status
- C.0: ff-merged claude/inspiring-mendel-g323f2 (session 8; contains all branches). Session moved onto env f_4 (HF reachable). pip OK, verify_state OK.
- RUNNING (background, resume from checkpoints if killed — same 4 restart commands as below; logs/*_s9.log):
  rf_aacdpc E3 A6 + S-A8 dropdom; A10 ESM2-150M/650M (embeddings recomputing, then E3); autocommit_rf.sh (trailer updated to session 9).
- RUNNING: R08 reproduction review (subagent, clean clone in scratchpad) -> REVIEW/review_R08.md + issues_R08.csv. If no output, rerun.
- NEXT unchanged (see session 8 NEXT below).

---
# HANDOFF (updated 2026-12-03, session 8 STOPPED on user request: account limit; continue in new account)
## STOPPED — restart these first (they resume from committed checkpoints; nothing is lost)
- rf_aacdpc E3 A6: cluster30 1075/2000 perms, random protocol not started. rf_aacdpc S-A8 (dropdom): cluster30 1150/2000, random not started. ~4 s/perm when the CPU is not shared -> ~3 h each.
- A10 ESM2-150M/650M: 150M embeddings were computed but are gitignored (data/interim/features) -> recomputed on restart; 650M embedding was in progress; no ESM E3 results yet. Needs Hugging Face reachable: in a new account create a personal env (e.g. f_4) allowing huggingface.co, us.aws.cdn.hf.co, cdn-lfs.huggingface.co, cdn-lfs-us-1.hf.co, rest.uniprot.org, www.ebi.ac.uk, ftp.ebi.ac.uk, zenodo.org, api.crossref.org.
- R08 reproduction review (subagent) was stopped before writing output -> rerun (brief: clean clone, follow README.md only, run_all --mode quick, regeneration chain, diff against committed outputs; output REVIEW/review_R08.md + issues_R08.csv).
Restart commands (from repo root, after `pip install -r requirements.txt`):
1. `PYTHONPATH=src OMP_NUM_THREADS=2 nohup python -m rprot.e3v2 rf_aacdpc > logs/e3_rf.log 2>&1 &`
2. `E3_DROP_DOMINANT=1 PYTHONPATH=src OMP_NUM_THREADS=2 nohup python -m rprot.e3v2 rf_aacdpc > logs/e3_rf_dropdom.log 2>&1 &`
3. `nohup bash scripts/run_a10_esm.sh > logs/a10_esm.log 2>&1 &`
4. `nohup bash scripts/autocommit_rf.sh > logs/autocommit.log 2>&1 &` (update its Claude-Session trailer to the new session)

## Session 8 summary
- C.0: ff-merged claude/upbeat-allen-bmwqow (session 7, contains all branches) -> STATE/branches.md.
- New personal cloud env **f_4** created and this session moved onto it (allows huggingface.co, us.aws.cdn.hf.co, cdn-lfs*, rest.uniprot.org, www/ftp.ebi.ac.uk, zenodo.org, api.crossref.org). No setup script yet: `pip install -r requirements.txt` is enough for the E3 runs.
- rf E3 resumed from checkpoints at ~4 s/perm (faster than session 7, which competed with ESM runs).
- DONE: R09-5 supp tables renumbered to first-citation order (S4 bootstrap, S5 secondary, S6 without dominant cluster, S7 descriptives); R06-1 running-cost paragraph + Supplementary Table S8; A10 item 2 (N_dev_near) written into Results + Methods (descriptive: without near-immune devs ESM2-8M/35M nominally above null, p 0.017/0.013); corrected the unverified 'mostly SERK' description (5/12 nearest BAK1; names in results/audit/ndev_near_names.tsv); AI statement no longer lists model identifiers; top-level README.md written (was missing).
- RUNNING: R08 reproduction review (subagent, clean clone) -> REVIEW/review_R08.md + issues_R08.csv.

## RUNNING (restart if killed; all resume from checkpoints)
1. `PYTHONPATH=src OMP_NUM_THREADS=2 nohup python -m rprot.e3v2 rf_aacdpc > logs/e3_rf_s8.log 2>&1 &`
2. `E3_DROP_DOMINANT=1 PYTHONPATH=src OMP_NUM_THREADS=2 nohup python -m rprot.e3v2 rf_aacdpc > logs/e3_rf_dropdom_s8.log 2>&1 &`
3. `nohup bash scripts/run_a10_esm.sh > logs/a10_esm_s8.log 2>&1 &` (needs HF host -> env f_4)
4. `nohup bash scripts/autocommit_rf.sh > logs/autocommit.log 2>&1 &`

## NEXT
1. After all E3 results exist: compute_statistics_v2 -> secondary_v2 -> compute_statistics_v2 -> e3_strata.py -> e3_extra.py -> compute_statistics_v2 -> make_tables -> make_figures -> render_manuscript (zero MISSING) -> check_numbers -> style_lint -> build_docx.
2. Write ESM2-150M/650M E3 (A10 item 1; own Holm family of 4) into Results + Table 4/S6; re-measure ESM throughput (timing.py) on an idle CPU (session-7 values: 35M 16x slower than 8M -> contaminated by load; not reported in text).
3. Apply R08 issues; R10 AE review; verifier (fresh subagent) on all open/partial incl. R06/R07/R09/A10; benchmark gate re-run (H.2).

## HUMAN BLOCKERS
- none (author placeholders + PRGdb reuse terms to confirm before submission).

---
# (session 7 handoff follows)
## Session 7 summary
- C.0: ff-merged claude/admiring-wright-yprb6r (session 6; contains every prior branch incl. E6/A9 perturbation experiment).
- CHECKPOINTING FIX (the recurring blocker): src/rprot/e3v2.py now checkpoints the permutation null with exact RNG state every 25 perms -> results/runs_v2/E3/<method>/checkpoint[_dropdom|_ndevfar].json. Resume reproduces an uninterrupted run EXACTLY (tests/test_e3_checkpoint.py). scripts/autocommit_rf.sh commits+pushes E3 progress every 15 min. So rf no longer restarts from scratch.
- Reviews run on current manuscript: R06 (compute, Major), R07 (competitor, Major), R09 (writing, Minor) -> REVIEW/review_R0{6,7,9}.md + issues_R0{6,7,9}.csv, merged into issues.csv.
- Amendment A10 pre-registered (experiments/PREREGISTRATION.md) BEFORE running, addressing R07: (1) ESM2-150M/650M in E3; (2) N_dev_near contamination sensitivity; (3) E6 encoding check. Scripts: a10_contamination.py, a10_e6_encoding.py, timing.py, run_a10_esm.sh.
- DONE this session: A10 item 2 (N_dev_near = 12/69; E1 56/57 without them; E5 crop dev share 24-37% -> 16-29%; results/audit/ndev_near.json) and item 3 (E6 encoding: only ~1% identical PRGminer encoding -> 'exact invariance' was unattainable; results/audit/e6_encoding.json). E3 ndevfar results for length/blast/esm8m/esm35m committed. timing.json (R06-1 pre-registered inference time + params).
- Manuscript fixes applied + rendered (check_numbers PASS, style_lint PASS, 348-word abstract): R09-1 (abstract 422->348, softened E6 claim), R09-2 (Holm family stated count-agnostically), E6 Methods+Results corrected (R07-5/R06-4 non-overlapping-encoding caveat; R07-6/R06-5 domain-deletion DOES lower prob vs control p=1.3e-14 but NLR-dominated, control for only 414/539, 1 N_dev), R06-3 softened 'confirmed mechanism' in Discussion.

## RUNNING WHEN STOPPED (user account limit) -> restart first, they RESUME from committed checkpoints
1. `PYTHONPATH=src OMP_NUM_THREADS=2 python -m rprot.e3v2 rf_aacdpc`  (was ~450/2000 perms done)
2. `E3_DROP_DOMINANT=1 PYTHONPATH=src OMP_NUM_THREADS=2 python -m rprot.e3v2 rf_aacdpc`  (was ~475/2000)
3. `bash scripts/run_a10_esm.sh` (ESM2-150M/650M embeddings NOT yet cached; this recaches then runs E3; needs HF host us.aws.cdn.hf.co reachable)
4. `bash scripts/autocommit_rf.sh &` (auto-commit E3 progress)

## NEXT (after rf results.json + A10 ESM results exist)
1. Chain: compute_statistics_v2 -> secondary_v2 -> compute_statistics_v2 -> e3_strata.py -> e3_extra.py -> a10_contamination.py -> a10_e6_encoding.py -> timing.py -> compute_statistics_v2 -> make_tables -> make_figures -> render_manuscript -> check_numbers -> style_lint -> build_docx. (render should then have ZERO [[MISSING]].)
2. Write the A10 results into Methods/Results (ESM2-150M/650M E3 row in Table 4 + its Holm family; N_dev_near sensitivity paragraph; E6 encoding already in text). Add R06-1 timing/params to a short Methods/Results paragraph + a supplementary table.
3. Supp table citation order: S7 still cited before S4/S5/S6 (R09-5) -> renumber supp tables to first-citation order (regex check in LOG).
4. Reviews not yet run on current ms: R08 (reproduction: clean clone + run_all --mode quick), R10 (AE). Then verifier (fresh subagent) on all open/partial incl. R06/R07/R09 + A10. Benchmark gate re-run (H.2).
5. issues.csv: R06/R07/R09 + A10 fixes need a verifier pass to close (author may not close own issues).

## Environment
- This account: Default env, no f_4 env. `pip install -r requirements.txt` OK (torch PyPI). blast/hmmer via apt OK. data/processed committed so rf needs no downloads. ESM2-150M/650M downloads need HF CDN host (us.aws.cdn.hf.co) -> create/switch to an env that allows it (see session-3 LOG for the f_4 env recipe), else A10 item 1 stays blocked (report as such, not fabricated).

## HUMAN BLOCKERS
- none (author placeholders + PRGdb reuse terms to confirm before submission).

---
# (earlier handoffs below)
# (session 6 handoff follows)
## Session 6 (branch claude/admiring-wright-yprb6r) — merge of two parallel lines + E6 integration
- C.0: discovered TWO independent session-2 lines both branched from base 631ac7c and never merged:
  * MAIN = claude/kind-euler-owjek1 (5 sessions; verifier cycles 2+3; reviews through R13; E5 crop proteomes; S-A8). ff-merged into this push branch.
  * claude/intelligent-euler-lvfov7 (2 sessions; redid E3 A6 -> numerically identical to MAIN = independent reproduction; wrote responses R05/R11/R12; added a NEW experiment: perturbation attribution of the released PRGminer, labelled "E5"/"A7" on that branch). Merged with `-s ours` (its tree superseded); kept items cherry-copied.
- The two lines pursued DIFFERENT novelty answers to R11-1 (FATAL): MAIN did crop-proteome consequence (E5); intelligent-euler did perturbation attribution. Both kept. Perturbation renumbered E6 / Amendment A9 (its "E5" collided with MAIN's E5=crops). src/rprot/e6.py, results/runs_v2/E6/ (predictions committed), stats block in compute_statistics_v2.py.
- E6 VALIDATED on this line (reproduces: dpc-shuffle 434/540 exact dP=0, 98.7% within 0.01, max 0.086 -> near-invariance, strict withdrawn; 0th-order shuffle 0.99->0.51 R, Wilcoxon p~1.6e-88; domain deletion barely changes call, NLR 98.5% still R). Integrated into manuscript as **Figure 8 / Table 7** + Methods/Results/abstract/intro/Discussion, framed as secondary CONFIRMATORY (A9 not independently time-separated: plan+run committed 3 min apart). render OK (only [[MISSING]] = rf, as before); style_lint PASS; 5 unit tests PASS.
- Imported intelligent-euler's divergent manuscript_src.md/PREREGISTRATION/HANDOFF/responses to archive/intelligent-euler/ for provenance. Kept MAIN's conservative E3 framing (rejected intelligent-euler's stronger "homology robustly separates" reframing; MAIN already has the fold-count fix 885ec6d).
- fig2/fig5 regenerated (pending R13 fixes applied this session).

## RUNNING (session 6, background, started 11:01Z) — THE blocking item
- rf_aacdpc E3 A6 then S-A8 drop-dominant: `logs/e3_rf_session6.log`; ~4h each (2000 perms x 2 protocols; RF already n_jobs=4). Script: scratchpad/run_rf.sh (A6 then E3_DROP_DOMINANT=1, touches results/runs_v2/E3/rf_aacdpc/ALLDONE). NOTE: every prior session (3,4,5 and lucid/upbeat/brahmagupta) had these KILLED on user request at account limit before finishing. If killed again, restart (method-level resume only, starts from scratch):
  1. `PYTHONPATH=src OMP_NUM_THREADS=4 python -m rprot.e3v2 rf_aacdpc`
  2. `E3_DROP_DOMINANT=1 PYTHONPATH=src OMP_NUM_THREADS=4 python -m rprot.e3v2 rf_aacdpc`

## Next actions (after rf results.json exists for rf_aacdpc, both A6 and dropdom)
1. `python scripts/compute_statistics_v2.py && python scripts/secondary_v2.py && python scripts/compute_statistics_v2.py && python scripts/e3_strata.py && python scripts/compute_statistics_v2.py && python scripts/make_tables.py && python scripts/make_figures.py && python scripts/render_manuscript.py && python scripts/check_numbers.py && python scripts/style_lint.py && python scripts/build_docx.py` (render should then have ZERO [[MISSING]]).
2. Verifier (fresh subagent) on: V3-1..9, R13, E6/A9 (scrutinise the not-time-separated caveat), and remaining partials. R08 reproduction, R10 AE.
3. Reviews never run on current manuscript: R06, R07, R09 (brief REVIEW/reviewer_brief_v3.md), then full review cycle. Benchmark gate re-run (H.2) incl. E6.
4. issues.csv: close R05-1 (corrected), R11-1/R11-5 (now addressed by BOTH E5 crops AND E6 perturbation).

## Environment (session 6)
- Default env (no f_4 env this account). `pip install -r requirements.txt` OK (torch from PyPI). `apt-get install ncbi-blast+ hmmer` FAILED (exit 100) but not needed for rf (AAC/DPC only); data/processed committed so no downloads needed for the rf chain. verify_state OK.

## HUMAN BLOCKERS
- none (author placeholders + PRGdb reuse terms to be confirmed by humans before submission). NOTE for humans: the rf E3 compute step is ~4-8h and has been interrupted by account limits in every session; a longer-running environment (or leaving the session alive) would let it finish.


---
# Earlier handoffs (session 5 and before)
## Session 5 (branch claude/kind-euler-owjek1) — STOPPED on user request (account limit)
- STOPPED: rf_aacdpc E3 A6 + S-A8 killed before finishing (no results.json); restart both commands under 'Stopped' below FIRST (start from scratch, ~2-3 h).
- STOPPED: reviews R06, R07, R09 killed before writing output; relaunch with REVIEW/reviewer_brief_v3.md. R13 DONE (Minor; fixes applied; Fig 5/Fig 2 code changed, figures need regenerating via make_figures.py after rf).
- After rf: compute_statistics_v2 -> secondary_v2 -> compute_statistics_v2 -> e3_strata.py (adds rf) -> compute_statistics_v2 -> make_tables -> make_figures -> render_manuscript -> check_numbers -> style_lint -> build_docx.
- Then verifier (fresh subagent) on V3-1..9, R13, and remaining partials; R08 reproduction, R10 AE; full review cycle.
- C.0: ff-merged claude/lucid-bell-ie00sm (session 4, most advanced). Default env again; `pip install -r requirements.txt && apt-get install -y ncbi-blast+ hmmer` OK; verify_state OK.
- RUNNING (background, started ~05:45Z): rf_aacdpc E3 A6 and S-A8 (logs/e3_rf.log, logs/e3_rf_dropdom.log; logs/ is gitignored). If the session dies, rerun the two commands under 'Stopped' below.
- RUNNING: independent verifier cycle 3 on all open/partial issues -> REVIEW/verification_cycle3.{csv,md}.
- DONE: verifier cycle 3 (28/52 closed; V3-1..9 logged). V3-1..9 fixed in author mode; R00-4, R01-6 (scripts/phase2_kinases.py), R04-3 (scripts/e3_strata.py, post hoc), V2-6, R02-1/R02-5 (title narrowed) addressed. Stats rerun with B=2000.
- Machine rebooted ~07:42Z; rf runs restarted 07:47Z. RUNNING: reviews R06, R07, R09, R13 (REVIEW/reviewer_brief_v3.md).
- DREM/PlantDRPpred evaluation blocked: Default env cannot reach figshare/zenodo/huggingface (optional upgrade).
- Then: stats/tables/figures/render chain; apply verifier verdicts to issues.csv; fix V3 problems; rebuild docx; rounds never run yet: R06-R10, R13 (minimum 14 rounds), then full review cycle.

## Session 4 (branch claude/lucid-bell-ie00sm)
- This account has NO f_4 environment (Default only). pip requirements + `apt-get install ncbi-blast+ hmmer` worked in Default; data/processed is in git, so rf E3 runs need no downloads. ESM/UniProt re-downloads would need the data hosts.
- rf_aacdpc A6 + S-A8 were restarted, then KILLED on user request at session end (account limit) before finishing; no results.json written. Restart both commands below first (method-level resume only, so they start from scratch).
- Env recipe if no f_4 env: `pip install -r requirements.txt && apt-get install -y ncbi-blast+ hmmer` (worked in Default env).
- DONE: S7 citation-order TODO: supp tables renumbered (S4 secondary, S5 E3 without dominant cluster, S6 E3 descriptives, S7 bootstrap).

## Environment (new session)
- Use cloud environment **f_4** (personal, recreated in session 3 for the new account; allows UniProt, EBI, Zenodo, PRGdb, Crossref/DataCite/OpenAlex, Hugging Face incl. us.aws.cdn.hf.co which now serves ESM2 weights). Its setup script installs ncbi-blast+, hmmer and requirements. Default env blocks these.
- Setup: `pip install -r requirements.txt` (torch from PyPI works); `python scripts/get_data_rprot.py` (all checksums OK incl. PRGdb5, Pfam);
  `git clone https://github.com/usubioinfo/PRGminer external/PRGminer && git -C external/PRGminer checkout 15322bf`;
  BLAST all-vs-all: `PYTHONPATH=src python -c "from rprot import blast_prep; blast_prep.v2_allvsall()"` (~15 min).
  ESM2 needs HF_HUB_DISABLE_XET=1 (set in features.py); revisions pinned.
## Done this session
- C.0 resume; v2 fold test fixed; amendments A7 (12-test E3 Holm + drop-dominant criterion; E5) and A8 (refit-without-dominant-cluster sensitivity).
- R11-1 response: label expansion infeasible (DECISIONS 2026-12-01) -> E5 crop-proteome consequence (src/rprot/e5.py).
- E5 done: arabidopsis, rice, tomato. ~24-30% of PRGminer calls with a characterised homolog (>=40% id) are nearest a developmental receptor; NLR rule 0; PRGminer score AUROC imm- vs dev-nearest ~0.52-0.54.
- E3 A6 (2000 perms) done: blast_nn (0.845, p=1/2001, drop_dominant 0.776 > q95 0.728 -> meets A7), length_lr. S-A8 done: blast_nn (cluster30 0.616, p 0.26; random 0.80), length_lr.
- R11-9 audit: 0/69 N_dev in PRGdb4/5 refs at >=90% id (results/audit/ndev_in_prgdb.json).
- Manuscript src: Methods (perm counts, Holm family, SVM subsample, E5), E3 Results/Discussion rewritten (signal within one family), new E5 Results subsection, external CIs, PRGdb audit, references fixed. Abstract and title NOT yet updated for E5/E3.
- issues.csv rebuilt in prescribed schema (scripts/merge_issues.py).
## Stopped on user request (session 3 end, account switch) — restart first
Only random forest remains for E3 (all other methods' results.json / results_dropdom.json exist):
1. `PYTHONPATH=src OMP_NUM_THREADS=2 python -m rprot.e3v2 rf_aacdpc`  (~2-3 h; resumes at method granularity)
2. `E3_DROP_DOMINANT=1 PYTHONPATH=src OMP_NUM_THREADS=2 python -m rprot.e3v2 rf_aacdpc`
Then: `python scripts/compute_statistics_v2.py && python scripts/secondary_v2.py && python scripts/compute_statistics_v2.py && python scripts/make_tables.py && python scripts/make_figures.py && python scripts/render_manuscript.py && python scripts/check_numbers.py && python scripts/style_lint.py` (only missing placeholder now: E3.methods.rf_aacdpc).
## Done session 3
- New env f_4 in new account (data hosts + us.aws.cdn.hf.co; setup script installs blast/hmmer/requirements). If the next account lacks it, recreate (see LOG).
- E5 all 6 species DONE; E3 esm8m/esm35m/svm A6 + S-A8 DONE; Holm: only BLAST passes (ESM2-35M nominal p 0.04, Holm 0.28).
- Verifier cycle 2 (REVIEW/verification_cycle2.*): 30 closed; 17 new issues V2-1..17 logged and FIXED in author mode (A6-A8 disclosed as non-blind; Table 4/S4 by protocol; FPS audit counts via script; Fig 1 redrawn; citation order; 300-dpi TIFF; secondary analyses S6; identity 40/60/90 sensitivity; run_all covers E5/S-A8/audits; PRGdb audit script).
- Also fixed: R02-4, R02-2, R02-3, R01-14, R01-6 (text + error analysis), R00-10 (print-year refs), R00-16 versions, R00-13/R00-4 (scripts/error_analysis.py), R04-6/R03-13 (S2 by script, bootstrap p), R04-3/R11-6/R11-7/R01-7 (scripts/e3_extra.py, Supp S7), R02-9, R02-11, R12-3, R00-15 (archive/), R00-20, R04-13, R04-15.
## Next
- After rf + render: fix S7 citation order; rebuild docx (scripts/build_docx.py); new verifier subagent on all partially_addressed issues (author may not close); then full review cycle (R0,R2,R3,R5,R7,R10,R11,R12) with 'previous reviewers were too lenient'; benchmark gate re-run.
- `python scripts/compute_statistics_v2.py && python scripts/make_tables.py && python scripts/make_figures.py && python scripts/render_manuscript.py && python scripts/check_numbers.py && python scripts/style_lint.py`
- Rewrite abstract + title (H.2 re-score) with E5 and S-A8; add Fig 7/Table 6 legends; rebuild docx; verifier subagent on R05/R11/R12 issues; reviews R07, R10, R02b, R03b (brief: REVIEW/reviewer_brief_v2.md, update key claims); benchmark gate re-run.
## HUMAN BLOCKERS
- none (author placeholders and PRGdb reuse terms to be confirmed by humans before submission)
