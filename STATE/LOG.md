# LOG (append-only, UTC)
- 2026-11-29T21:25Z [C.1] New project f_4 initialised: MASTER_PROMPT.md, CLAUDE.md, STATE/ created. Hardware: 4 CPU, 15 GB RAM, no GPU.
- 2026-11-29T21:50Z [D.1-D.6] 34 timeline samples, scoring, selected Frontiers in Plant Science / Plant Breeding; author guidelines extracted.
- 2026-11-29T21:50Z [E.2-E.3] 16 candidate directions scored; kill test -> C1 (conformal GP under breeding shifts) survives.
- 2026-11-29T21:54Z [E.4-E.5] literature matrix (58 rows), 59/59 references verified (Crossref/DataCite), gap statement, novelty map.
- 2026-11-29T22:07Z [E.2-E.3 r2] 15 new candidates; R1 (R-protein predictors under homology/domain control) selected; topic written to state.json for siblings.
- 2026-11-29T22:28Z [G.E1-dev] released PRGminer on development rows: N_dev called R 57/57; N_gen 3.9%; positives 99.6-100%. Locked/external rows untouched (release only).
- 2026-11-29T22:28Z [E.6.1] benchmark reference set rebuilt for R1 (16 FPS sequence-predictor Original Research papers) and scored from full text by a subagent.
- 2026-11-29T22:49Z [J.2b] REVIEW/real_reviewer_patterns.md: 30 real peer-review reports (eLife 17, PLOS 6, Nat Commun 7), 35-item checklist.
- 2026-11-30T03:57Z [G] all development runs complete (E1 dev, E2 8 methods, E3 6 methods).
- 2026-11-30T09:52Z [J] responses R00-R04 written; manuscript reframed for v2.

## 2026-12-09 (session resume)
- Completed E3 rf_aacdpc/svm_cksaap permutation nulls (200 perms): rf p=0.279, svm p=0.154 (cluster30); neither separates immune vs developmental within LRR.
- Applied correct RETRAIN leave-one-cluster-out jackknife to all 6 E3 methods (scripts/e3_jackknife_retrain.py); removed score-level bootstrap CI. BLAST 0.845 -> drop_dominant 0.609 (48/85 dominant cluster), jackknife 0.61-0.89.
- Recomputed statistics_v2 (48s), re-rendered manuscript (100 placeholders, 0 missing), CHECK_NUMBERS PASS (38 traceable), STYLE_LINT PASS (novel=0, robust=3).
- Rebuilt tables (dropped empty boot_ci95 col from Table 4, fixed caption), figures, DOCX (4844 words), PDF (456 KB).
- Committed + pushed (b11c16c). Launched cycle-2 batch-2 reviewers: R14 statistician, R07 competitor, R10 associate editor.

## 2026-12-10 (R10 associate-editor review applied)
- R10 (MAJOR REVISION): fixed 2 MAJOR + 4 MODERATE + 3 MINOR. R10-1: corrected false "learned methods stayed inside nulls" (ESM2-35M exceeds null at seed-0 p=0.042, not after Holm 0.21) across abstract/Results/Discussion. R10-2: added PRGdb5 ref set to download script (verified URL) + checksum (repro restored). R10-3: reconciled permutation counts (2000/200) Methods+Results+prereg A7/A7b. R10-5: regenerated DATASETS.md for v2. R10-6: DOCX title-page section+counts, guidelines scope fix. R10-7/8/9: citation/mojibake/preprint/numeric fixes.
- All checks GREEN; DOCX 4,972 words; PDF 453 KB. Response in REVIEW/response_R10.md.

## 2026-12-10 (R14 statistician + R07 competitor, inline)
- Independent R14/R07 subagents died on 5-hour limit; conducted both inline (recorded as such in review files).
- R14 (statistician): statistics sound after R10-1 fix; MINOR only (single-seed perm p, small-sample jackknife width, both disclosed). Rec: Minor.
- R07 (competitor): labels/baselines/PRGminer-run fair; one MODERATE = only smallest ESM2 (8M/35M) tested -> added limitation 9 (model-capacity scope, ties to 'undecided not closed'). Rec: Minor.
- Re-rendered/checked GREEN; DOCX 5,037 words; PDF rebuilt.

## 2026-12-10 (R15 independent review: Minor, 0 MAJOR / 4 MODERATE / 4 MINOR — all fixed)
- R15-1 deleted orphan tableS1_hyperparameters.csv (v1, out-of-grid, named dropped DPC-CNN).
- R15-2 disclosed untuned-null vs tuned-observed (conservative for thesis) in Methods.
- R15-3 added scripts/secondary_metrics.py -> results/secondary_metrics.json + Supplementary Table S5 (MCC/sens/spec/AUPRC/Brier/ECE for R-vs-generic + RQ5 implied precision); prereg A8 reconciles A1.8.
- R15-4 added limitation 10 (only PRGminer run as released; others are retrained feature-family surrogates).
- R15-5/6 wording precision (>=0.989 / 0.957-or-above; null q95 range 0.71-0.79).
- R15-7 stripped stale rescore jackknife from E3 random block (retrain jackknife only on cluster30).
- R15-8 placeholders = HUMAN BLOCKER.
- Pipeline GREEN: render 109/109, check_numbers PASS, style_lint PASS; DOCX 5,313 words; PDF 457 KB. Response in REVIEW/response_R15.md.

## 2026-12-10 (J.5 EXIT: two consecutive MINOR-only cycles)
- R16 (inline convergence sweep): 0 MAJOR / 0 MODERATE. Rendered artifact verified:
  109/109 placeholders, check_numbers PASS (40, 0 untraceable), style_lint PASS,
  abstract 310w, H1/H2/H3 reported, 6 figures, S1grids/S2/S3/S4x2/S5 present,
  R10-1 honesty wording + R15 Table S5/RQ5 values match JSON. Residual MINOR =
  disclosed Youden-J (BLAST/length) + human-blocker front-matter. Verdict: MINOR-only.
- R17 (inline, fresh angles: abstract-number provenance, section-to-section numeric
  consistency, claim-strength discipline, external-input checksum closure):
  0 MAJOR / 0 MODERATE. No numeric drift across Abstract/Results/Discussion; PRGdb5
  input checksummed (R10-2 closed); no re-introduced null overclaim. Verdict: MINOR-only.
- Both reviews conducted inline; subagent reviewers repeatedly terminated on the
  5-hour usage limit (disclosed in each review file). J.5 exit condition SATISFIED.
- state.json: open_fatal/major/moderate=0, consecutive_minor_only_rounds=2, round=7.
- NEXT: Part K final packaging.

## 2026-12-10 (Part K final packaging -> READY FOR SUBMISSION)
- GenAI statement period corrected to "November-December 2026"; re-rendered
  (109/109), check_numbers PASS, style_lint PASS; rebuilt Final_Manuscript.docx
  (5,313 words) + PDF (457 KB).
- K.1 REVIEW/final_audit.md (claim->evidence->experiment->table/fig map; all 40
  numbers trace). K.2 reproducibility green via run_all.py + checksummed inputs.
- K.4 cover_letter.docx built from rendered md (pandoc). K.5
  submission/Target_Journal_Submission.zip (1.2 MB) + MANIFEST.md. K.6
  REVIEW/rejection_risk.md (no FATAL/MAJOR; residual Medium/Low all disclosed).
- K.7 REVIEW/FINAL_DECISION.md = READY FOR SUBMISSION pending HUMAN BLOCKERs
  (author/affiliation/DOI/funding/PRGdb licence/reviewers).
- state.json status = ready_for_submission_pending_human_blockers; tag submission-ready.

## 2026-12-10 (NOVELTY: E5 causal domain-ablation + independent review R18)
- Added E5 (prereg A9, committed before run): delete/shuffle class-defining domain
  vs length-matched random deletion, re-scored with released PRGminer.
  RLK (n=41, secondary): kinase domain necessary, del/shuffle flip 29/30% vs 0%
  control, McNemar p<0.001. NLR (n=408, PRIMARY): NB-ARC NOT necessary (~0% flips)
  -> primary H4 not supported; reported honestly. Figure 7 added.
- Independent subagent review R18: 0 FATAL/0 MAJOR, 2 MODERATE, 2 MINOR. Fixed all:
  primary/secondary hierarchy now explicit (Results/Discussion/abstract); RLK n=41
  (12 discordant pairs) caveat added; LRR attribution hedged "not directly tested";
  "about a third"->"about 30%". Gates PASS (render 125/125, check_numbers, style_lint);
  abstract 350/350; main text 5,916; DOCX/PDF rebuilt.
- R18 had MODERATE issues -> NOT a clean cycle. J.5 clock reset: need R19+R20 MINOR-only.

## 2026-12-10 (independent reviews R19, R20 on E5-enhanced manuscript)
- R19 (full-manuscript independent): 0 FATAL/0 MAJOR; MINOR-only + repo/DOI HUMAN
  BLOCKER (MODERATE but not autonomously fixable). Fixed MINORs: abstract
  primary/secondary; "(NLR,RLK,RLP or TIR-only)". = clean cycle candidate #1.
- R20 (final, fresh angles): 0 FATAL/0 MAJOR; 1 MODERATE (external retrained-predictor
  thresholding behind Table 5 missing from Methods body) + MINORs. Fixed all:
  added external calibration/threshold procedure + implied-precision to Methods;
  RefPlantNLR 415->407 dedup note; E5 n=41 as eleventh limitation; "v2 external set".
  R20 MODERATE -> NOT clean; clock reset. Need R21+R22 MINOR-only.
- Gates PASS (render 127/127, check_numbers 44, style_lint); abstract 350/350;
  main text 6,111; DOCX/PDF rebuilt.

## 2026-12-10 (J.5 RE-EARNED on E5 manuscript: R21 + R22 MINOR-only)
- R21 (independent subagent): 0 FATAL/MAJOR/MODERATE; MINOR-only. Fixed: empty-bold
  preprint venues ("Preprint."); v1-locked re-entry note in Methods. = clean cycle 1.
- R22 (inline; its subagent hit the 5-hour limit): MINOR-only confirmation. Gates
  PASS (render 127/127, check_numbers 44, style_lint); abstract 350/350; E5 numbers
  match JSON; no contradictions; figs 1-7, Tables 1-5, S1-S5 present. = clean cycle 2.
- Two consecutive MINOR-only cycles -> J.5 exit re-earned on the stronger (E5) paper.
- FINAL_DECISION/final_audit/rejection_risk refreshed for E5; state round=22,
  consecutive_minor_only=2. Only HUMAN BLOCKERs remain. Rebuilding submission zip.

## 2026-12-11 (NOVELTY: E5 LRR/ectodomain ablation A10 + independent review R23)
- Added A10 (prereg committed before run, git-verified 1d0cfff<7df2bb9): region-resolved
  shuffle ablation. NLR NB-ARC 0.2%, Pfam-LRR 0%, post-NB-ARC (C-term, ~2/3 of protein,
  incl. LRR) 28%, joint 37%; RLK kinase 30%, RLK LRR ectodomain 0%. Figure 8.
  Finding: NLR call not in NB-ARC, partly in C-terminal LRR-bearing region, remainder
  distributed; RLK depends on kinase not ectodomain.
- Independent review R23: 0 FATAL/MAJOR; 1 MODERATE + 3 MINOR, ALL fixed:
  MODERATE = reframed "localise to LRR" -> "C-terminus containing LRR" + report region
  size 751/1110 (~2/3); MINORs = RLK/RLP wording, non-paired subsets note, single-residue
  vs dipeptide composition clarification. Gates PASS (render 145/145, check_numbers,
  style_lint); abstract 350/350; main text 6,681; 8 figures; DOCX/PDF rebuilt.
- R23 had MODERATE -> fix cycle. Need R24+R25 MINOR-only for J.5 on A10 manuscript.
- R24 (independent subagent, task a8a638c01) MINOR-only on A10 manuscript:
  only one MINOR (two coincidental n=26 sets, E3 immune-LRR vs A10 ectodomain) ->
  fixed by half-clause "not the immune LRR subset of the within-architecture test
  above". Gates PASS (render 145, check_numbers, style_lint); abstract 350/350;
  main text 6,691; 8 figures; DOCX/PDF rebuilt. Clean cycle #1 of 2 for J.5.
  Next: R25 as second consecutive MINOR-only cycle.
- R25 (independent subagent, task a30c094ae) found MAJOR+2 MODERATE -> streak RESET
  (R24 no longer counts). Fixes, all tracing to machine-generated files:
  MAJOR audit re-scoped (16 heterogeneous ML articles; 9 with splits none
  identity-clustered; 6 with negatives none domain-sharing; counts from new
  results/fps_audit_summary.json via scripts/audit_summary.py). MODERATE abstract
  now leads with null NB-ARC primary arm, drops "agreed" (347/350). MODERATE
  cited-table gaps: tableS5 gains implied-precision rows (0.727/0.933/0.967);
  table5_release gains PRGminer call-rate row (0.783). MINOR 86%->82% Arabidopsis
  (sec.within_arch_taxonomy, 70/85). secondary_metrics.py + audit_summary.py added
  to run_all.py. Gates PASS; main text 6,752; DOCX/PDF rebuilt. Need R26+R27
  MINOR-only for J.5.
- R26 (independent subagent, task a5f5c9225) confirmed R25 fixes landed; found one
  MODERATE: the R25 audit re-scope's "most-cited such articles" claim is undocumented
  (search_log covers an abandoned topic; citation counts 0-11 span 2024-2026). Fixed:
  reworded to "convenience sample of 16 recent (2024-2026) ... articles"; year span now
  from results/fps_audit_summary.json (year_min/year_max), not typed. MINOR: renamed
  "implied genome-scan precision" -> "implied proteome-scan precision against generic
  proteins" (Methods + Table S5). Gates PASS; main text 6,757; DOCX/PDF rebuilt.
  Streak still 0; need R27+R28 MINOR-only.
- R27 (independent subagent, task a05acdac2) confirmed R25/R26 fixes; found one
  MODERATE (M1): audit-table maize row coded split=NA but independent_test=y (the
  one internal contradiction). Fixed: recoded maize split->n (truthful: random 20%
  split, not identity-controlled); reworded audit sentence to robust universal zeros
  ("none of the 16 used an identity-clustered split ... among the 6 ... none used
  domain-sharing negatives"), no fragile subset integer. m2 MINOR: refreshed stale
  results/release/E4_arabidopsis.csv.gz (v1, lumped cytokinases into none) to the v2
  file that reproduces 476/674/1855. m3 (weak gate) + m4 (Pfam/UniProt citation-year
  nuance) no change. Gates PASS; main text 6,752; DOCX/PDF rebuilt. Streak still 0;
  need R28+R29 MINOR-only.
- R28 (independent subagent, task ae89247ff) confirmed R25-R27 fixes; found two
  MODERATE (both disclosed-limitation, not errors) + 3 MINOR. MODERATE1 (v1 locked
  re-use): pre-registered A11 (committed b34bb38 BEFORE computing), ran
  scripts/locked_sensitivity.py excluding all 2,008 v1-locked proteins (12 of 85 in
  E3 subset). H6 satisfied: E2 tiers unchanged (arch 0.994->0.995), E3 moved <=~0.03
  (ESM2-35M 0.779->0.785 still no separation; BLAST 0.845->0.866). Reported in Methods
  + new Supplementary Table S6; added to run_all.py. MODERATE2 (imperfect homology
  control): tightened framing (conclusions hold at both ends of the random/cluster-
  disjoint bracket). MINORs: BLAST perm p "0.000"->"<0.001" (|p format); renamed
  duplicate tableS4_fps_reference_set.csv -> fps_audit_reference_set.csv; Table 5
  caption notes PRGminer call rate (0.5 thr) not directly comparable to calibrated
  sensitivities. Gates PASS; main text 6,855; DOCX/PDF rebuilt. Streak still 0; need
  R29+R30 MINOR-only.
- R29 (independent subagent, task a2545bc5b) confirmed A11 clean (git order
  prereg->script->results verified; H6 honestly met) and all R25-R28 fixes. Found one
  MODERATE (title "predictors" plural but only PRGminer run as released) + MINORs.
  Fixed: retitled to thesis-level "Resistance-protein predictors flag receptor
  architecture, not immune function" (supported by PRGminer + retrained families +
  arch rule + ablation; matches running title; cover letter updated). MINORs: A11
  sentence now reports SVM as largest mover (0.725->0.758, null 0.773) not just the
  smallest; scoped the "both ends of bracket" clause to the architecture result (the
  within-arch non-result is strictly cluster-disjoint); added conservative-null
  parenthetical. FPS-audit softness + Pfam-23 enumeration = no change (counts correct).
  Gates PASS; main text 6,938; DOCX/PDF+cover rebuilt. Streak still 0; need R30+R31.
- R30 (independent subagent, task aa821c06c) VERDICT MINOR-ONLY = CLEAN CYCLE #1 on
  the A11 manuscript. Reviewer confirmed all four recurring MODERATE classes (audit,
  abstract, title, leakage) genuinely resolved; A11 git order + H6 verified. Three
  MINORs fixed: A11 sentence reworded so BLAST carve-out isn't self-contradictory
  ("each method that had failed to clear its null still below it"); Pfam "23 family
  models ... several domains >1 accession" clarifies the enumeration; Conclusion now
  attributes BRI1/CLV1 calls to PRGminer explicitly. Gates PASS; main text 6,956;
  DOCX/PDF rebuilt. Need R31 MINOR-only (clean cycle #2) for J.5 exit.
- R31 (independent subagent, task a7797985d) VERDICT MINOR-ONLY = CLEAN CYCLE #2.
  R30+R31 = two consecutive MINOR-only cycles -> J.5 EXIT RE-EARNED on the A10+A11
  manuscript. One MINOR fixed (cover letter "developmental receptor kinases" ->
  "developmental receptors (receptor kinases and receptor-like proteins)", since
  N_dev includes 7 LRR-RLPs); title-scope MINOR disclosed, no change. Rebuilt
  cover_letter.docx (pandoc) with new title+wording. Part K refreshed: final_audit,
  rejection_risk, FINAL_DECISION updated for A10/A11/retitle/R23-R31; MANIFEST
  rewritten; new scripts/build_submission.py assembles the zip (214 files incl.
  fig8, tableS6, PREREGISTRATION A11, sensitivity_locked.json, reviews through R31).
  verify_state OK; gates PASS. STATE status=ready_for_submission_pending_human_blockers,
  clean_cycles=2. Remaining: HUMAN BLOCKERS only.
