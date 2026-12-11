# K.6 Rejection-Risk Report

Honest assessment. No claim of zero risk or guaranteed acceptance. Format:
RISK / EVIDENCE / SEVERITY / MITIGATION / FIXED?

### 1. Novelty
- RISK: Reframing (predictors recognise architecture/homology, not immune
  function) could be read as "negative/confirmatory" rather than novel.
- EVIDENCE: Prior predictors (PRGminer, prPred) report ~100% accuracy and are
  offered for discovery; none were tested against domain-matched developmental
  receptors with experimental evidence. This controlled re-evaluation is new.
- SEVERITY: Medium. MITIGATION: Abstract/Intro frame it as a diagnostic
  mechanism result with a concrete, actionable consequence (architecture-rule +
  length match learned methods); external PRGdb5 adds a forward test. FIXED? Yes,
  framing in place; residual reviewer-taste risk remains (cannot be eliminated).

### 2. Methodology
- RISK: Retrained surrogates of competitor methods may not equal released tools.
- EVIDENCE: Only PRGminer is run as released; others are feature-family
  re-implementations. SEVERITY: Medium. MITIGATION: Limitation 10 discloses this
  explicitly; the headline E1 result uses the *released* PRGminer. FIXED? Yes
  (disclosed, not hidden).

### 3. Dataset
- RISK: Small immune-vs-developmental matched set limits power.
- EVIDENCE: E3 locked subset n=26 positives / 59 negatives, 11 clusters.
  SEVERITY: Medium. MITIGATION: Pre-registered minimum detectable effect and
  label-permutation null; conclusions are explicitly "cannot separate", matched
  to the power available. FIXED? Yes (framed within power).

### 4. Statistics
- RISK: Multiple methods × metrics inflate false positives.
- EVIDENCE: Holm correction applied; Wilson CIs; permutation nulls (2,000 perms
  for most methods, 200 for rf/svm, disclosed). SEVERITY: Low. MITIGATION:
  ESM2-35M seed-0 nominal exceedance reported as not significant after Holm;
  10-seed mean inside null. FIXED? Yes.

### 5. Reproducibility
- RISK: Stranger cannot rebuild numbers.
- EVIDENCE: run_all.py + checksummed downloads (PRGdb5 now included, R10-2
  closed); every manuscript number read by a script from results/. SEVERITY:
  Low. MITIGATION: gates PASS this session. FIXED? Yes.

### 6. Baselines
- RISK: Weak/strawman baselines.
- EVIDENCE: Length-only, Pfam architecture rule, BLAST nearest-neighbour, AAC+DPC
  RF, CKSAAP SVM, ESM2 (8M/35M) — baselines were NOT weakened; architecture rule
  and length match learned methods, which is the point. SEVERITY: Low.
  MITIGATION: none needed. FIXED? N/A.

### 7. Generalisation
- RISK: Only Arabidopsis-centric / curated receptors.
- EVIDENCE: External PRGdb5 <40% identity forward test included. SEVERITY:
  Medium. MITIGATION: Discussion limits scope claims; external set shows the
  pattern holds. FIXED? Partially (scope limited honestly).

### 8. ESM2 model-capacity scope
- RISK: Only small ESM2 (8M/35M) tested; a larger PLM might separate classes.
- EVIDENCE: CPU-only constraint. SEVERITY: Medium. MITIGATION: Limitation 9
  states the question is "undecided, not closed" for larger models. FIXED? Yes
  (disclosed).

### 9. Writing / formatting / citations
- RISK: Formatting or citation errors at desk check.
- EVIDENCE: style_lint PASS; citations verified (Altschul, Calle García 2022,
  Cesari, Duhan & Kaundal); DREM flagged as preprint. SEVERITY: Low.
  MITIGATION: Final_Manuscript.docx/pdf built and inspected. FIXED? Yes.

### 10. Secondary-metric threshold optimism (Table S5)
- RISK: BLAST/length sensitivity/specificity use Youden-J on eval data
  (optimistic). SEVERITY: Low (MINOR). MITIGATION: disclosed in the table's
  threshold column; probabilistic methods use fixed 0.5. FIXED? Yes (disclosed).

### 10b. E5 causal-ablation sample size (RLKs)
- RISK: The causal RLK result rests on n=41 receptor-like kinases; a reviewer may
  call the effect-size estimate (~29–30% flips) noisy. SEVERITY: Low–Medium.
  EVIDENCE: McNemar exact p<0.001 (12 vs 0 discordant); n stated in text/figure.
  MITIGATION: n reported transparently; the NLR arm (n=408) is large and
  unambiguous; conclusion is directional (domain necessary/not necessary), not a
  precise effect size. FIXED? Disclosed; sample size is intrinsic to available
  experimentally labelled receptors.

### 10c. E5 LRR-ablation definitions and control (A10)
- RISK: The NLR "LRR region" is defined positionally (C-terminal to NB-ARC), a
  heuristic, because Pfam detects LRRs in only 56/413 NLRs at ~4% coverage; and
  the length-matched random-delete control is infeasible for these large regions.
  SEVERITY: Low–Medium. EVIDENCE/MITIGATION: both the Pfam under-detection and the
  positional-proxy nature are disclosed in Methods/Results; the composition- and
  length-preserving in-place shuffle is used as the controlled comparison (NB-ARC
  0.2% vs LRR region 28%), so the effect is not a length/size artifact; the joint
  shuffle flips only 37%, i.e. ~63% survive, honestly reported as a distributed
  remainder. FIXED? Disclosed; interpretation proportionate.

### 11. Integrity / compliance
- RISK: AI-use non-disclosure; data-licence issues. SEVERITY: High if present.
  EVIDENCE: Generative AI statement present and accurate; public data only;
  PRGdb reuse flagged (HUMAN BLOCKER). FIXED? Yes for AI disclosure; PRGdb
  licence confirmation is a human blocker.

### 12. Timeline (measured vs target)
- RISK: Journal submission-to-acceptance exceeds target. EVIDENCE: journal
  selected with measured median ≤70 days (journal_selection/). SEVERITY: Low.
  MITIGATION: documented. FIXED? N/A (selection criterion met).

## HUMAN BLOCKERS (cannot be resolved autonomously; do NOT block analysis)
- Author names, affiliations, corresponding-author email.
- Repository URL + Zenodo DOI (Data Availability Statement).
- Funding statement.
- PRGdb reuse-licence confirmation.

**Overall: No FATAL or MAJOR risks open. Residual risks are Medium (reviewer
taste on framing/scope) and Low, all disclosed. Remaining hard blockers are
submission-time human inputs.**

---

## Update — 2026-12-11 (post A10 + A11, R23–R31)

- **§ Leakage / robustness (was Medium):** materially reduced. The pre-registered
  A11 sensitivity analysis (Supplementary Table S6) shows both primary results are
  robust to excluding the 2,008 first-version locked-test proteins, and the
  imperfect-homology-control limitation is framed as a random/cluster-disjoint
  bracket with BLAST as the explicit upper bound. Residual risk Low–Medium
  (a reviewer may still ask for a full retrain excluding them; the evaluation-level
  + E3-retrain check plus amendment A2 addresses the reported results).
- **§ Over-claim / scope (was Medium):** reduced by the retitle to a mechanism-level
  claim ("flag receptor architecture, not immune function"), the single-released-tool
  caveat in limitation 10, explicit PRGminer attribution of the BRI1/CLAVATA1 calls,
  and the honest NLR-primary-arm null in the causal ablation. Residual reviewer-taste
  risk Low–Medium, all disclosed.
- **§ Audit representativeness (new, from R25–R27):** the 16-article Frontiers audit
  is now described as a heterogeneous convenience sample; claims are the robust
  universal zeros (0/16 identity-clustered splits; 0/6 with-negative-set used
  domain-sharing negatives). Residual risk Low.
- No FATAL/MAJOR open. The J.5 exit (two consecutive MINOR-only cycles, R30+R31) is met.
