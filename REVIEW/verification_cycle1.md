# Verification of review-cycle-1 issues (independent verifier, J.3b)

Scope: each of the 75 issues in `REVIEW/issues.csv` was re-adjudicated against the **current** files (benchmark v2 + revised manuscript), not the response letters. Evidence sources inspected: `manuscript/manuscript.md`, `experiments/PREREGISTRATION.md` (amendments A1-A5), `src/rprot/{build_sets,sets,e2v2,e3v2,release_v2}.py`, `scripts/compute_statistics_v2.py`, `scripts/{check_numbers,style_lint,leakage_audit}.py`, `run_all.py`, `results/statistics_v2.json`, `data/processed/rprot_proteins.tsv`, `data/LEAKAGE_AUDIT.md`, `results/audit/cross_partition_identity.json`, `tables/`, `supplementary/`, `figures/`, `literature/`, `journal_selection/`.

`verifier_status`: **closed** = substantive concern resolved; **partially_addressed** = core addressed but named gaps remain; **open** = not addressed / still broken; **obsolete** = no longer applicable in v2.

## Counts by severity x status

| Severity | closed | partially_addressed | open | obsolete | total |
|----------|-------:|--------------------:|-----:|---------:|------:|
| FATAL    | 1 | 1 | 1 | 0 | 3 |
| MAJOR    | 14 | 8 | 0 | 0 | 22 |
| MODERATE | 12 | 15 | 1 | 0 | 28 |
| MINOR    | 5 | 12 | 3 | 2 | 22 |
| **Total**| **32** | **36** | **5** | **2** | **75** |

## Spot-check verdicts (all PASS)
- NOT and IEP annotations excluded: `build_sets._quickgo` filters `QUALIFIER` starting NOT and `GO EVIDENCE CODE == IEP`. D_dual class exists (17 proteins, never trained).
- ZAR1 kinase **Q9ZU46 = D_dual**, TMM **Q9SSD1 = D_dual** (neither is an immune positive); XA21 **Q1MX30 = P_imm_exp**; NLR ZAR1 **Q38834 = P_imm_exp**.
- Tier/matched AUROCs computed **within outer folds** and fold-weighted (`e2v2.tier_metrics`), pooled-OOF dropped.
- Nested tuning inside outer folds (`e2v2.run` -> `inner_tune` per fold; `e3v2.cv_scores` inner 3-fold per fold).
- E3 permutation null + Holm present (`e3v2`, `compute_statistics_v2`); manuscript BLAST **0.845 / p_holm 0.0299**, ESM2-35M **0.779 / 0.240**, ESM2-8M 0.716, RF 0.666, length 0.318 all match `results/statistics_v2.json`.
- External = PRGdb 5.0 new references, coverage-free best hit **<40%** (n=23) / <90% (n=85).
- Title/abstract no longer claim "not immune function" as established (title: "flag developmental receptor kinases as plant immune receptors"; abstract: question "undecided" + minimum detectable effect).
- `python scripts/check_numbers.py` -> PASS; `python scripts/style_lint.py` -> PASS.

## Still-open FATAL / MAJOR

### Fully open (status = open)
- **R00-2 (FATAL)** — Author/affiliation/corresponding/CRediT/funding/REPOSITORY_URL/DOI are all still placeholders in `manuscript.md` (L5-9,117,125,129). Deferred to human authors by the response; remains a submission blocker.

### Not fully closed (status = partially_addressed) — FATAL and MAJOR
- **R00-1 (FATAL)** — Dangerous overclaim resolved (title/abstract reframed to "undecided"; "descriptive" removed; E3 null+MDE added; locked -> Supplementary Table S3 history). Gap: the body never states the pre-registered locked-CI RQ4 rule or that it was met, never defines "best model", and the 5-cluster locked set's uninterpretability lives only in PREREG amendments, not the manuscript text.
- **R00-4 (MAJOR)** — PRGminer reframed as architecture-by-design (Phase II). Gap: no per-class breakdown of PRGdb misses; no author contact.
- **R01-6 (MAJOR)** — Proteome split into receptor/cytoplasmic-kinase/other; kinases named. Gap: non-receptor R genes (Pto, mlo, Lr34, executors) not discussed; PRGdb sensitivity not broken down by class; NLRtracker/NLR-Annotator not run.
- **R02-1 (MAJOR)** — DREM, PRGdb5, R-Predictor cited and title reframed. Gap: **WheatRPred still uncited**; DREM/R-Predictor not scored (weights not public — justified).
- **R02-2 (MAJOR)** — Protocol precedent now credited (Kapoor&Narayanan, DataSAIL, Protify, DeepLoc). Gap: Paul et al. 2026 (ESM-2 contrast), Sidorczuk 2022, Park&Marcotte 2012 not cited; the ESM-2-interpretation contrast with Paul et al. is not made.
- **R02-3 (MAJOR)** — RGA concept (Sekhwal 2015) cited and reframed; PRGminer Phase I vs II discussed. Gap: RGAugury and PRGdb3/DRAGO2 still uncited.
- **R03-1 (MAJOR)** — See R00-1; same core-resolved-but-rule-not-stated gap, plus "best model" undefined.
- **R04-3 (MAJOR)** — E3/matched now within LRR subclass with a null that absorbs the "no-kinase" shortcut; TIR-only excluded. Gap: no length-matched E3; no explicit sub-architecture-rule baseline.
- **R04-6 (MAJOR)** — Title/heading tempered; locked -> S3. Gap: body does not state the criterion was met and why it is distrusted; Table S3 still presents 5-cluster percentile CIs and no valid-resample counts.

All other MAJOR issues (R00-3,5,6,7; R01-2,3,4,5; R03-2,3,4; R04-1,2,4) are **closed**.

## Recurring unresolved threads (MODERATE/MINOR)
- **Number presentation 98.6% (Abstract L15) vs 99% (Results L77 / Discussion L99)** for 68/69 developmental receptors persists, although `check_numbers` passes because both trace to 0.9855 (R00-17, R01-13, R02-11, R03-12, R04-15).
- **Reference formatting** errors persist: Cesari mojibake (L153), truncated Jones&Dangl / FLS2 titles, Altschul single-author, empty DREM/Rafailidis venues, Song line break (R00-10, R02-10 **open**).
- **Internal repo paths** still in manuscript text and all table captions (R00-19 **open**).
- **16-FPS-article audit** cited as "Supplementary Material" but not actually deposited in `supplementary/` (R00-8, R02-6).
- **Literature artefacts** (`literature/matrix.csv`, `novelty_map.md`) still label R-Predictor "review" and PlantDRPpred "Jain et al." and omit the 2026 works (R02-9 **open**).
- **Journal selection** still set to Plant Breeding with stale genomic-selection rationale; no cover-letter/scope-statement file (R00-14 **open**).
- **requirements.txt lacks torch** and **ESM2 model revision is unpinned** (`from_pretrained` has no `revision=`), despite the response claiming both fixed (R04-7).
- Pre-registered secondary metrics **MCC / Brier / ECE / sensitivity-specificity / Newcombe / identity-sensitivity AUROCs** are still not surfaced in `statistics_v2.json` or tables (AUPRC computed per-run only) (R03-5, R04-11).
- Figures 1 and 4 are **never cited in the body**; Fig 5 precedes Fig 4; TIFFs are RGB but dpi metadata is 1, not 300 (R00-9).

## Obsolete
- **R03-14, R04-14** — concern the retrained single-seed DPC-CNN, which is dropped entirely from v2 (PREREG A3).

## Note on minor residual label questions (not blocking)
Q9FT77, Q9SN38 and Q9C5Q9 (flagged in R01-1 as NOT/IEP-only) remain `P_imm_exp`; the code filter is correct, so these are presumed to carry valid non-NOT / non-IEP experimental GO:0006952 evidence. The specifically named contaminants (ZAR1-RLK, TMM) are correctly removed, so R01-1 is closed.
