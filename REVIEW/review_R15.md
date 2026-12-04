# Review R15 (round 6): E7-E10 (function-transfer horizon, geometry, positive control, calibration)

Reviewer: independent, strict. Scope: only E7-E10 (amendments A12-A15) and the text that reports them. Only FATAL/MAJOR issues are listed.

## Summary

E7 is the most solid of the four: its main result (no method, homology or ESM2, separates immune from developmental receptors within an architecture below about 40-50% identity) matches the output files. But the one positive claim it adds, that ESM2-650M "transferred one step further than homology", which appears in the Abstract, is Monte-Carlo noise. E9 is meant to show that the flat horizon is "biology, not power", and it does not support that. Its architecture controls are inflated by the coverage rule in the identity definition. Its `anycov` output is a mislabeled copy of `cov50`. Its only within-architecture control has 6 negatives in one stratum, and the embedding there performs below chance, the opposite of "similar". And detecting AUROC≈1 properties says nothing about power for a moderate effect. E8's "6-fold" headline is the most favourable of three metrics; one of the others (silhouette) reverses for ESM2-8M. E10's retrained-model result follows from the design (developmental receptors were never in training). Its "least overconfident" ranking contradicts the ECE it reports. None of E8-E10 is labelled exploratory in the manuscript. They were added in a "novelty iteration ... to secure reviewer interest" (STATE/DECISIONS.md:81-84).

Re-analyses run for this review (CPU < 5 min, scripts in the session scratchpad, no repo files changed):
(a) re-seeded cluster bootstrap and paired ESM−BLAST bootstrap from `results/runs_v2/E7/scores_*.csv.gz`;
(b) E9 BLAST arm re-run with the true `anycov` identity (`e7_analysis.anycov_identity`);
(c) label-permutation and random-feature check of the leave-one-out scoring design. ESM embeddings are not cached locally (`data/interim/features/e7_*.npz` absent), so ESM arms were not re-run.

## Issues

### R15-1 (MAJOR) — "ESM2-650M transfers one step further than BLAST" is bootstrap noise, not a difference
- Where it appears: Abstract (manuscript_src.md:17, "the language model transferred marginally further than homology under a strict identity definition"); Results :133; Discussion :155; Fig. 9 caption :213.
- `results_anycov.json`, cap 40%: ESM2-650M kNN stratified AUROC 0.620 (lo 0.51) vs BLAST 0.622 (lo 0.42). The point estimates are identical. The "horizon" difference comes only from the ESM lower bound sitting at 0.51.
- Re-running the same 2,000-resample cluster bootstrap with 5 other seeds gives ESM lower bounds of 0.496, 0.498, 0.493, 0.493 and 0.508. So in 4 of 5 seeds the ESM horizon equals BLAST's (50%). Under `cov50` the ESM lower bound is 0.492-0.503.
- Paired bootstrap of ESM − BLAST at cap 40: 95% CI [−0.22, +0.21] (anycov) and [−0.19, +0.25] (cov50). There is no evidence of any difference.
- `anycov` is the post hoc A12-addendum definition (PREREGISTRATION.md:147, "Labelled post hoc/exploratory in any report"). Methods :69 calls it only "a secondary definition". The pre-registered H7 (PREREGISTRATION.md:145) was not supported under the primary definition, and the paper never says so.
- Fix: remove the claim from the Abstract, Results, Discussion and caption. State that H7 was not supported. If a comparison is kept, use a paired difference.

### R15-2 (FATAL for the claim) — E9 does not show that the immune-function horizon is "biology, not power"
- Where it appears: Results :135 ("This horizon is a property of the biology, not of the method's power ... not an artefact of too few proteins or too weak a method"); Discussion :155 ("so the flat immune-function horizon is biological, not a power limit").
- Kinase-present and LRR-present are architecture labels with AUROC 0.98-1.00 at most caps (`e9_cov50.json`). Detecting an effect of that size says nothing about power to detect a moderate within-architecture effect: immune-vs-developmental only reaches AUROC 0.77-0.83 even at the 100% cap.
- The only within-architecture control (RD vs non-RD) is degenerate. It has n=86 with only 6 non-RD proteins, all in LRR-RLK, so it is a single stratum (re-analysis).
  - The curve is non-monotone: 0.65 at 50%, 0.78 at 40%, 0.47 at 35%.
  - The bootstrap CIs are implausibly narrow ([0.99, 0.99] at caps 100-80).
- The RD horizon (40%) is one step below the BLAST immune horizon (50%) and equal to the ESM2-650M immune horizon under anycov (40%). That is not "far below".
- A power claim needs a power analysis: injected or simulated labels with a known effect size of the observed magnitude, or a balanced within-architecture control.

### R15-3 (MAJOR) — E9 positive-control horizons are inflated by the identity definition, and the "anycov" output is a mislabeled duplicate
- src/rprot/e9.py:48 always loads the `cov50` matrix from identity.npz. The `idmode` argument only changes the output filename. As a result `results/runs_v2/E7/e9_anycov.json` (added in 5a0e54b) is byte-for-byte the cov50 result.
- Under cov50, identity is set to 0 when the best HSP covers <50% of the shorter sequence. A shared kinase or LRR domain in a long receptor is therefore never removed: at the 20% cap the median query still keeps 68 of 124 references. 31 pairs have cov50 identity 0 but any-coverage identity ≥50%.
- That inflates exactly the domain-presence labels E9 tests. Re-run with the true anycov identity (BLAST arm):

  | Label | cov50 horizon (reported) | true anycov horizon |
  |---|---|---|
  | kinase_present | 20% | 30% (AUROC 0.53 at 25%, 0.30 at 20%) |
  | lrr_present | 30% | 35% (0.70 at 30%, 0.10 at 25%) |

- The Discussion's "kinase or LRR architecture down to 20-30%" (:155) depends on the leaky definition.

### R15-4 (MAJOR) — "the embeddings were similar" in E9 contradicts the output
- Results :135 says "(BLAST horizons; the embeddings were similar)".
- For RD vs non-RD, ESM2-650M kNN has horizon None. Its AUROC is 0.24-0.34 from the 100% to the 35% cap, and the CI upper bound is below 0.5 at 70-35% (e.g. 0.31 at 40%): systematically below chance (`e9_cov50.json`).
- For kinase_present the ESM horizon is 30%, against BLAST's 20%.

### R15-5 (MAJOR) — E7 embedding scores are confounded by cross-architecture references; unexplained below-chance AUROCs are not reported
- The kNN and LR scores (src/rprot/e7_analysis.py:29-47) use all allowed references of every architecture.
- Function and architecture are strongly confounded in this set (E8 projection.csv):
  - Lectin-RLK: 22 of 23 immune.
  - LRR-RLK: 52 of 63 developmental.
- So the embedding score for a query largely measures architecture similarity. Within a stratum this adds noise or inverts the ranking.
- Evidence of inversion:
  - kin35m_lr stratified AUROC is 0.12-0.13 at caps 100-35, with the CI upper bound 0.28-0.37 (`results_cov50_seg.json`). Flipped, that is 0.87, above BLAST.
  - esm650m_lr unstratified AUROC is 0.22-0.24 at caps ≤30.
- With random features and permuted labels, the leave-one-out design gives AUROC ≈0.47-0.51, so this is not an artefact of leave-one-out.
- The ESM "no further than homology" horizons and the domain-resolved "did not lower the horizon for any model" (:133) are therefore a test of a confounded scorer, not of what the representation contains. The paper does not report or discuss these strongly informative inverted scores.
- Fix: score within architecture class (references restricted to the query's architecture) and re-derive the horizons.

### R15-6 (MAJOR) — E7 statement on unstratified AUROC contradicts the outputs
- Results :133 says "pooled across architectures, every method kept an apparent AUROC near 0.8 at all identities". The outputs disagree:

  | Method | Unstratified AUROC | Definition |
  |---|---|---|
  | BLAST | 0.68 / 0.62 / 0.61 at 30 / 25 / 20% | cov50 |
  | BLAST | 0.40 / 0.39 / 0.56 at 30 / 25 / 20% | anycov |
  | ESM2-650M kNN | 0.37 / 0.36 at 25 / 20% | cov50 |
  | ESM2-650M LR | 0.23 at 30% and below | — |
  | length | 0.64 at all caps | — |

- The sentence is labelled "the point" of the stratification argument.

### R15-7 (MAJOR) — E7/E9 effective sample size is far too small for the horizon claims and their generalisation
- 125 proteins fall in only 14 clusters at 30% identity. Two clusters (36 and 48 proteins) hold 67% of the data, and five clusters are singletons.
- The percentile cluster bootstrap over 14 units is unstable: lower bounds move by ±0.01-0.02 between seeds, which is enough to move a horizon (R15-1).
- The horizon rule (first cap where the lower bound is ≤0.5) is applied to 11 caps × 11+ methods with no correction.
- Caps 100-50 remove almost nothing: median references per query is 124 down to the 60% cap and 123 at 50%, and the median nearest identity is 57%. So the "horizon at 50%" is set by a small minority of queries, mostly within the two big clusters.
- Yet the Abstract and Results generalise to "Immune function is therefore predictable from sequence only among receptors with a characterised homolog above roughly 40-50% identity" (:133) and to plant receptors in general.
- This must be framed as specific to this labelled set, with the cluster composition reported.

### R15-8 (MAJOR) — E8 "6-fold" headline overstated; metric selection; A13 primary statement fails for one model
- The "6.4-fold" / "about 6-fold" (:139, :155) is a ratio of distance-based R² (0.487 vs 0.076). The other pre-specified metrics are much weaker:

  | Metric (ESM2-650M) | Architecture | Function | Ratio / gain |
  |---|---|---|---|
  | Distance-based R² | 0.487 | 0.076 | 6.4× (reported) |
  | Silhouette | 0.185 | 0.096 | ≈1.9× |
  | kNN purity gain over base rate | 0.38 | 0.21 | ≈1.8× |

- For ESM2-8M the silhouette is higher for function (0.085) than for architecture (0.075). The A13 primary statement ("architecture silhouette/kNN-purity/R² exceeds the function values for every embedding", PREREGISTRATION.md:152) therefore fails for one representation. Yet the text says "every ESM2 embedding organised proteins by architecture far more than by immune function", and the Fig. 10 caption says "architecture dominates for every representation".
- A13 asked for CIs "where applicable"; none are reported for the ratio. The R² ratio also depends on how finely architecture is classed (5 classes vs 2).
- Architecture is assigned from Pfam domains of the same sequences, so "embeddings organise by architecture" is close to tautological.
- "Immune and developmental receptors are interleaved within [territories]" (:139, :215) is false for Lectin-RLK (22/23 immune).

### R15-9 (MAJOR) — E10 retrained-model result is by construction; ranking contradicts reported ECE; PRGminer part restates E1
- E2 retrained models were trained only on P vs N_gen (src/rprot/e2v2.py:62, "N_dev and D_dual never trained"). Their high probabilities on developmental receptors are an out-of-distribution consequence of the training design, not a calibration finding. Methods :81 calls them "out-of-fold cluster-disjoint probabilities" without saying this.
- "the composition random forest ... was also the least overconfident" (:143) uses mean p only. By the pre-specified ECE (positives + developmental), RF is the worst-calibrated model: 0.28 vs PRGminer 0.13, ESM2-8M 0.12, ESM2-35M 0.11 (`E10/results.json`).
- "The models that best capture architecture are therefore the most confidently wrong" is a causal reading of 3-4 models, with no uncertainty and no measure of "architecture capture".
- PRGminer's 99% > 0.9 on 69 developmental receptors restates E1 (68/69 called R). The Discussion (:155) counts it among "three further analyses [that] converge", which is not independent evidence.

### R15-10 (MAJOR) — Exploratory, post hoc analyses presented with confirmatory framing
- Git timestamps: A13-A15 were committed at 04:56 and the results at 05:01 (34ff4e3 → 148fb7b), so the plan does precede the results commit. But:
  - (i) A13 was silently edited inside the results commit 148fb7b (UMAP → t-SNE) with no dated deviation note.
  - (ii) The A12 addendum is dated "22:50Z" but was committed at 22:18 (d50a25a). It was written after seeing the ESM2-8M pilot.
- The Methods for E8-E10 (:73, :77, :81) never say "exploratory". "Amendment A13/A14/A15" reads as pre-registered confirmatory work, and Results :135 states a confirmatory conclusion.
- All four experiments were added after the main results were known, as "novelty iteration 3 ... to secure reviewer interest" (STATE/DECISIONS.md:81-84; PREREGISTRATION.md:144 says E7 is exploratory).
- The post hoc status of `anycov` is not disclosed (see R15-1).

## Verdict

- **E7:** can stay if R15-1, R15-5, R15-6 and R15-7 are addressed. Specifically:
  - drop the ESM > BLAST claim from the Abstract, Results, Discussion and caption, and state that H7 was not supported;
  - correct the unstratified-AUROC sentence;
  - restrict the conclusion to this 14-cluster set;
  - report or resolve the inverted embedding scores, preferably by re-scoring within architecture.
- **E9:** not sound as written. Its central inference (R15-2) is unsupported, and its numbers depend on a leaky identity definition and a mislabeled anycov file (R15-3, R15-4). Remove the "biology, not power" claim. Either drop E9, or redo it with the true anycov identity, a balanced within-architecture control and an explicit power analysis.
- **E8:** keep only as a descriptive, exploratory figure. Report all three metrics with CIs, drop "6-fold", and correct "every embedding" and "interleaved".
- **E10:** keep only the PRGminer part, as a short restatement of E1. Either remove the retrained-model comparison or disclose that developmental receptors were never in training, and correct the RF ranking.

As currently written, E7-E10 strengthen the paper's narrative more than the data allow. The headline additions (an ESM advantage, a "biological" horizon, a 6-fold geometry effect, "confidently wrong" architecture detectors) are not supported.
