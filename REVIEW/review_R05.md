# Review R05 — Data and generalisation

Reviewer focus (assigned): v2 dataset validity and label quality, the dual-function class,
the leakage re-audit and residual cross-fold identity, taxonomic bias, and external validity.
All checks below are read-only reproductions run in /tmp against the committed code and results
files (src/rprot, data/processed/rprot_proteins.tsv, data/interim/v2_allvsall.blastp.tsv,
results/statistics_v2.json). Numbers I quote as "verified" were recomputed, not taken on trust.

Default stance per brief: reject unless the paper proves otherwise. My recommendation is **Major
Revision**: the core negative message (predictors flag receptor/kinase architecture, not function)
is robust and well supported, but the one *positive* functional claim — that within LRR receptors
BLAST homology separates immune from developmental receptors (AUROC 0.845, p_holm 0.03) — is **not
robust** and is stated as established fact in the abstract, results, discussion and conclusion.

---

## 1. Headline finding: the within-LRR BLAST result rests on a single identity cluster

The E3 "immune vs developmental LRR receptor" subset is 85 proteins (26 immune, 59 developmental)
in 11 clusters at 30% identity. I reproduced the cluster composition (src/rprot/e3v2.py →
sets.load_benchmark().matched_sub):

| clu30 rep | n | immune | dev |
|-----------|----|--------|-----|
| **Q9LYN8** | **48** | **13** | **35** |
| Q8GYF5 | 9 | 1 | 8 |
| F4HTV4 | 8 | 5 | 3 |
| C0LGQ9 | 6 | 0 | 6 |
| Q8LKZ1 | 6 | 4 | 2 |
| (6 more) | 1–2 each | | |

**One cluster (Q9LYN8) is 48/85 = 56% of the entire subset.** Under cluster-disjoint CV this
cluster lands whole in one test fold (verified: seed-0 fold 0 = exactly those 48 proteins,
within-fold AUROC 0.889, weight 48). Because the reported metric is fold-weighted, that single
fold determines the headline number.

I reran BLAST nearest-neighbour transfer (cluster30, 10 seeds) exactly as e3v2 does:

- **Full subset:** AUROC 0.8447 (seed SD 0.0051) — reproduces the paper's 0.845.
- **Drop the largest cluster (Q9LYN8):** AUROC **0.616** (seed SD 0.010).
- **Leave-one-cluster-out jackknife (mean over seeds):** dropping Q9LYN8 → 0.616; dropping
  Q8GYF5 → 0.666; every other cluster → 0.84–0.89.

So the brief's question — *does 0.845 survive if you drop the largest cluster?* — the answer is
**no**: it collapses to 0.62, essentially the top of the permutation null.

I also reran the permutation test with 2000 permutations (the paper uses 200, where the reported
p = 1/201 is the achievable floor):

- Full subset, seed-0 split: obs 0.845, null mean 0.577, null q95 0.728, **null max 0.820**;
  p = 0.0005, Holm×6 = **0.003**. So on the *full* subset the permutation p is robust to more
  permutations (no null draw reaches 0.845) — I give the authors credit here.
- **Drop Q9LYN8, seed-0 split:** obs 0.610, null mean 0.524, q95 0.737; p = **0.259**,
  Holm×6 = **1.0**. The significance disappears entirely.

**Interpretation.** The positive BLAST signal is not a property of "LRR receptors" in general; it
is a property of one Arabidopsis-dominated 30%-identity cluster of 48 receptors. The per-seed SD
(0.005) looks like a precise, robust estimate but only reflects reshuffling of cluster-to-fold
assignment (the 48-member cluster always moves as a block), so it **massively understates
uncertainty**. The honest estimate of uncertainty is the cluster-level jackknife range 0.62–0.89,
and the E3 table reports **no cluster-bootstrap CI at all** (unlike E2). This is a MAJOR issue and
is arguably fatal to Claim 3 as currently worded.

The manuscript discloses "the within-architecture test rests on 11 identity clusters, so it can
only detect a strong signal" (Discussion, limitation 2) but does **not** disclose that one cluster
is the majority of the data and carries the whole result. The abstract ("BLAST ... separated the
two, AUROC 0.84"), Results ("BLAST ... scored 0.845, above its null"), Discussion ("the only
feature that told immune from developmental receptors apart was homology ... AUROC 0.84") and
Conclusion all state it as an established finding. This is the pervasive overclaim.

Required fix: report the E3 cluster-bootstrap CI; report the drop-largest-cluster / leave-one-
cluster-out sensitivity; and downgrade the claim to "the within-architecture signal is dominated
by a single 30%-identity cluster of (largely Arabidopsis) LRR receptors and does not survive its
removal; we therefore cannot establish a homology signal that generalises across LRR clusters."
Note this does **not** destroy Claim 5 (the honest "undecided whether a learned signal beyond
homology exists"), because the learned-vs-BLAST comparison is relative; but it removes the
positive BLAST assertion.

## 2. Taxonomic bias — Arabidopsis dominates every functional set (real-reviewer pattern #7)

Verified organism composition:

- **N_dev (developmental negatives):** 60/69 Arabidopsis (87%), 7 rice, 1 petunia, 1 maize.
- **E3 LRR developmental subset:** 51/59 Arabidopsis (86%).
- **D_dual (dual-function):** 16/17 Arabidopsis.
- **P_imm_exp (non-NLR immune positives):** 54/101 Arabidopsis; most of the rest tomato/rice.

The entire immune-vs-developmental contrast — the one novel functional claim — is effectively an
Arabidopsis LRR-receptor contrast. R18 (RefPlantNLR) was criticised by real referees for exactly
this ("dataset biased towards a few species, mostly Arabidopsis"). There is **no held-out-species
or held-out-clade analysis**, so transfer beyond Arabidopsis is untested. Because Q9LYN8 (section 1)
is itself Arabidopsis-heavy, the headline BLAST number is close to an in-genus, in-cluster result.
MAJOR; at minimum this must be quantified in the text and framed as a limitation on external
validity of Claim 3, not buried in a single clause of limitation 1.

## 3. External validity — n=23 is too small for the sentence it carries

External set: PRGdb 5.0 reference R genes new since v4.0, <40% identity to any benchmark protein,
n=23 (primary); n=85 at <90% (sensitivity). Verified single logged v2 access
(results/test_access_log.csv row 3). Points:

- **PRGminer 18/23 = 78% (Wilson CI 58–90%)** is fine as a point estimate for an architecture-
  detection claim.
- The sentence "every retrained method called a majority R at the threshold giving 95% specificity"
  is **not supported at n=23**. From results/statistics_v2.json, keep40 sensitivities: esm35m 0.957,
  esm8m 0.913, **svm_cksaap 0.652 (CI 0.449–0.812)**, **rf_aacdpc 0.609 (CI 0.408–0.778)**,
  length_lr 0.304, blast_nn 0.000. Two of the four learned methods have Wilson CIs that cross 0.5,
  so "majority" is not statistically established for them; and if "retrained method" is read to
  include length and BLAST baselines, the sentence is simply false. The wording must be fixed and
  the CIs shown.
- **BLAST = 0/23 (and 0/85).** The method that is the paper's hero for within-LRR separation
  (section 1) recovers *zero* of the genuinely novel external R genes. This is an important,
  under-discussed result: homology transfer fails completely on <40%-identity sequences, which
  directly limits the "homology is the basis of discovery" narrative. It deserves a sentence in
  the Discussion, not just a 0.0 cell in Table 5.
- The external set contains **no developmental receptors**, so it provides *no external test of the
  central immune-vs-developmental claim at all* — it only confirms architecture detection. The
  manuscript should say this explicitly rather than let "external set" imply the main claim was
  externally validated. MAJOR/MODERATE.

## 4. Leakage re-audit — honestly reported, but the residual *is* the BLAST signal

The v2 audit (data/LEAKAGE_AUDIT.md; results/audit/cross_partition_identity.json) now reports the
residual: in seed-0 cluster-disjoint folds, **100% of positives have a cross-fold training hit at
≥30% identity and 55% at ≥50%** (dev: 100% / 47.8%). The 0–100 identity-unit fix (commit 1f06f1e)
and the explicit Methods paragraph + limitation 6 are the right disclosure, and I credit the
authors — this is handled honestly and is a genuine improvement over a hidden claim of "30%
cluster-disjoint = <30% between folds".

However, the honest reader must then notice that the E3 BLAST result **is** this residual: BLAST
nearest-neighbour transfer scores high precisely because cross-fold homology survives, and that
homology is concentrated in Q9LYN8 (section 1). The manuscript frames BLAST as "an upper bound"
(limitation 6, Methods) which is the correct framing for the *relative* learned-vs-BLAST comparison,
but it is inconsistent with also asserting BLAST 0.845 as a standalone positive finding in the
abstract and conclusion. Make the framing consistent: BLAST 0.845 is an upper bound that is
dominated by residual within-cluster homology, not a demonstrated generalisable signal. MODERATE.

## 5. Label quality and the dual-function class

- **BAK1/SERK3 (Q94F62)** is labelled a pure immune positive (P_imm_exp), not D_dual. BAK1 is the
  textbook dual co-receptor — it is required both for BRI1 brassinosteroid signalling (development)
  and for FLS2/EFR immunity. It is not in D_dual because the dual class requires an *experimental*
  GO:0032502 (developmental process) annotation, and BAK1's developmental role is annotated under
  other terms. This shows the D_dual class is defined by exact GO-term bookkeeping, not biology, so
  it under-counts true dual receptors. D_dual is also tiny (n=17, 16/17 Arabidopsis) and never
  enters training. The paper acknowledges in general terms that "absence of an immune annotation
  does not prove no immune role," but should (a) state that known dual co-receptors such as BAK1/SERK
  may sit in the immune-positive or developmental-negative sets, and (b) show how the E3 result moves
  if a handful of such suspects are reassigned. MODERATE.
- The 68/69 (98.6%) developmental call rate **is** robust to label choices — but trivially so. I
  verified against the proteome run (results E4): PRGminer calls 100% of LRR-RLK, 95.5% of LRR-RLP,
  100% of Lectin/LysM-RLK, 94% of NLR. Any reasonable receptor-architecture developmental set will
  be called R at ≈95–100%, so the exact N_dev membership is immaterial and the Wilson lower bound
  stays >90%. This robustness is real, but it also exposes the finding as close to tautological
  (developmental receptors have receptor architecture; PRGminer flags architecture). That is the
  paper's intended point and I accept it, but the framing should concede the near-circularity
  (real-reviewer pattern #29) rather than present 98.6% as a surprising discovery. MODERATE.

## 6. Minor / numerical

- Results §1 says PRGminer called developmental receptors R at "99%"; the value is 98.6% (68/69)
  and the abstract correctly says 98.6%. Align the Results text. MINOR.
- E3 permutation p is computed on the seed-0 fold split only, n_perm=200 for BLAST (floor = 1/201).
  My 2000-permutation rerun confirms the *full-set* p is stable (Holm 0.003), so this is not itself
  a problem — but it should be stated that the p is single-split, and the cluster-dominance
  (section 1), not the permutation count, is the real fragility. MINOR.

---

## What is solid (for fairness)

- The core claim that composition/PLM predictors and PRGminer separate R from generic proteins no
  better than a Pfam architecture rule (0.994) and largely than log-length (0.95) is well supported
  and reproduces in results/statistics_v2.json.
- The 68/69 and 17/17 calls, the proteome inventory (705/729 receptors called), nested tuning,
  within-fold tier AUROCs, permutation nulls and cluster-bootstrap CIs (E2) are a careful, honest
  framework, a clear improvement on v1.
- Reproducibility is high: every number I checked recomputes from committed code and data.

## Scores (1–10)

- Novelty: 6 — valuable re-evaluation/negative-result paper, but incremental; the one positive
  functional result does not hold.
- Rigour: 5 — careful design undermined by a central positive claim that rests on one cluster and
  is not disclosed as such.
- Statistics: 5 — good CI/permutation machinery overall, but E3 reports seed-SD (0.005) that
  understates uncertainty by ~20×, no cluster-bootstrap CI for E3, and n=23 overreach.
- Reproducibility: 8 — code runs, results files committed, all checks reproduced.
- Clarity: 7 — well written with an explicit limitations section, but abstract/conclusion overstate
  the BLAST homology result relative to the data.
- Journal fit: 7 — fits the Frontiers in Plant Science benchmark/negative-result genre.

## Recommendation: **Major Revision**

Conditions: (1) report E3 cluster-bootstrap CI and the drop-largest-cluster / leave-one-cluster-out
sensitivity, and downgrade the BLAST-separates-immune-from-developmental claim in the abstract,
results, discussion and conclusion to a single-cluster-dominated upper bound that does not survive
removal of that cluster; (2) quantify Arabidopsis dominance of every functional set and state that
cross-species/cross-clade transfer of Claim 3 is untested; (3) fix the "every retrained method
called a majority R" sentence (show CIs; two methods cross 0.5) and state that the external set
contains no developmental receptors and so does not test the central claim; discuss BLAST 0/23;
(4) address dual co-receptors (BAK1/SERK) in the label scheme and show E3 sensitivity to a few
reassignments; (5) align the 99%/98.6% figure.
