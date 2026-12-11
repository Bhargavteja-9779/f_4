# K.1 Final Consistency Audit — claim → evidence → experiment → table/figure map

All numbers below are read by `scripts/check_numbers.py` from committed
machine-generated files in `results/` (the script PASSES: 40 typed numbers, 0
untraceable). Primary source: `results/statistics_v2.json`,
`results/secondary_metrics.json`, `results/release_v2/external_metrics.json`.

| # | Claim (manuscript) | Number | Source file / key | Experiment | Table/Figure |
|---|---|---|---|---|---|
| 1 | Released PRGminer calls almost all immune positives "R" | 468/471 = 99.4% | statistics_v2 E1.P.rate=0.9936 | E1 | Fig 2, Table 2 |
| 2 | It also calls nearly all developmental receptors "R" | 68/69 = 98.6% | statistics_v2 E1.N_dev.rate=0.9855 | E1 | Fig 2, Table 2 |
| 3 | …and every dual-function receptor | 17/17 = 100% | statistics_v2 E1.D_dual.rate=1.0 | E1 | Table 2 |
| 4 | But few generic plant proteins | 4.4% | statistics_v2 E1.N_gen.rate=0.0436 | E1 | Fig 2, Table 2 |
| 5 | …even length-matched generics | 3.4% | statistics_v2 E1.N_gen_len.rate=0.0340 | E1 | Fig 4 |
| 6 | N_dev vs N_gen call-rate difference is not chance | p=3.2e-89 | statistics_v2 E1.fisher_Ndev_vs_Ngen_p | E1 | text |
| 7 | Immune-vs-developmental separation (within matched LRR receptors) is weak for every method | BLAST 0.760; ESM2-35M 0.652; ESM2-8M 0.661; length 0.373; Pfam 0.500; RF 0.416; SVM 0.425 (cluster-disjoint matched AUROC) | statistics_v2 E2.*.cluster30.matched.mean | E2 | Fig 3, Table 3 |
| 8 | On the locked held-out subset, ESM2-35M exceeds its own null only nominally at seed 0, not after Holm; 10-seed mean inside null | obs_seed0=0.7937; fold mean=0.7787 | statistics_v2 E3.methods.esm35m_lr.cluster30 | E3 | Fig 5, Table 4, Table S3 |
| 9 | BLAST's apparent separation rests on one dominant cluster and collapses on the retrain leave-one-cluster-out jackknife | 0.845 → 0.609 | state key_results E3_blast_retrain_jackknife (e3_jackknife_retrain.py) | E3 | Fig 5, Table 4 |
| 10 | On external PRGdb5 at <40% identity, PRGminer still calls most "R" | 18/23 = 78.3% | statistics_v2 external.prgminer.keep40.rate | External | Table 2 |
| 11 | RQ5: implied precision for immune function among architecture calls, against generic proteins | 0.73 (π=0.01) – 0.97 (π=0.10) | secondary_metrics.json rq5_implied_precision | A1.8 | Table S5 |
| 12 | Causal ablation: deleting/shuffling the kinase domain flips ~29–30% of RLK R calls vs 0% for length-matched control (McNemar p<0.001); n=41 | 0.293 / 0.295 / 0.000; p=2.44e-4 | e5_ablation.json groups.RLK | E5 (prereg A9) | Fig 7 |
| 13 | Causal ablation: deleting/shuffling NB-ARC flips ~0% of NLR R calls (H4 NOT supported for NLRs); n=408 | 0.000 / 0.0022 / 0.0088 | e5_ablation.json groups.NLR | E5 (prereg A9) | Fig 7 |
| 14 | Region-resolved (shuffle): NLR LRR-bearing region (post-NB-ARC) flips 28% vs NB-ARC 0.2%; joint 37%; Pfam-LRR 0% (n=56); RLK LRR ectodomain 0% (n=26) | 0.282 / 0.367 / 0.000 / 0.000 | e5_ablation.json lrr_groups | E5 ext (prereg A10) | Fig 8 |

## Consistency checks performed
- Title ↔ abstract ↔ Results ↔ Discussion: headline quantities (rows 1–10)
  appear with identical values in each section (no numeric drift) — verified
  in R17.
- Every experiment named in the text (E1, E2, E3, external, A1.8 secondary
  metrics) has a results file and a table/figure.
- Every conclusion is hedged to the evidence: "predictors recognise receptor
  architecture/homology, not immune function" (rows 1–5, 7); "within LRR
  receptors no method robustly separates immune from developmental after
  multiple-testing correction" (rows 7–9); undecided-not-closed framing
  retained (ESM2 only at 8M/35M; limitation 9).
- AI-use statement present and accurate (Methods + Generative AI statement).

## Reproducibility (K.2)
`run_all.py` regenerates all results, tables and figures from committed inputs
(data re-downloaded with checksums via `scripts/get_data_rprot.py`, PRGdb5
included). This session re-ran the render + gates: render 109/109,
check_numbers PASS, style_lint PASS; DOCX 5,313 words; PDF 457 KB. No manual
numbers anywhere in the manuscript.

Pre-registration integrity for E5: `git log` confirms prereg amendment A9 (commit
f583d42) was committed BEFORE the E5 script and results (commit abcd04a), and the
LRR extension prereg A10 (commit 1d0cfff) BEFORE its results (commit 7df2bb9). The
NLR NB-ARC non-result is not a deletion artifact (NB-ARC is ~13.5% of the protein;
deletion leaves a ~966-aa LRR receptor, min 384 aa). For the large post-NB-ARC and
joint regions the length-matched random-delete control is rarely feasible
(n_control_eligible 17 and 3), so the composition-preserving shuffle is the
controlled measure and the manuscript reports it as such, not the underpowered
McNemar.

**Audit verdict: CONSISTENT. No claim unsupported by a committed results file.**

---

## Update — 2026-12-11 (A10 + A11; review rounds R23–R31; retitle)

Since the last audit the manuscript gained the A10 LRR/region ablation and the
A11 pre-registered locked-test sensitivity analysis, and was retitled to
"Resistance-protein predictors flag receptor architecture, not immune function".

- **Gates (this session):** render 163/163 placeholders, check_numbers PASS (43
  numbers, 0 untraceable), style_lint PASS, verify_state OK. DOCX main text 6,956
  words; abstract 347/350; PDF rebuilt. 8 figures, Tables 1–5, Supplementary S1–S6.
- **Pre-registration integrity (git-verified):** A9 (f583d42) < E5 results; A10
  (1d0cfff) < its results; **A11 (b34bb38) committed BEFORE the sensitivity script
  (65e6bd5) and results (10aeea9)**. Every manuscript number still reads from a
  committed results file.
- **A11 sensitivity:** excluding all 2,008 first-version locked proteins (12 of 85
  within-architecture) leaves the E2 tier AUROCs unchanged (architecture rule
  0.994→0.995) and the within-architecture AUROCs within ~0.03 (ESM2-35M
  0.779→0.785, still below its null; SVM 0.725→0.758 below its null 0.773; BLAST,
  the nominal separator, 0.845→0.866). Decision rule H6 met — conclusions robust.
- **Review loop:** R25 (MAJOR audit over-claim) → R26/R27 (MODERATE audit wording /
  coding) → R28 (MODERATE v1-locked re-use → A11; MODERATE homology framing) → R29
  (MODERATE title scope → retitle) → **R30 and R31 both MINOR-only** (independent
  subagents), the two consecutive clean cycles required.

**Audit verdict: CONSISTENT. No claim unsupported by a committed results file; the
J.5 exit condition is met.**
