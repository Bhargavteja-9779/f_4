# Review R10 — Associate Editor synthesis (Plant Bioinformatics)

Role: handling editor. This is not a re-derivation of every technical point (reviewers R06, R07, R09,
R13 have done that in earlier cycles); it is a decision-oriented synthesis of the open concerns after
the full E3 set (all methods), the crop-proteome consequence (E5), the perturbation attribution (E6),
and the contamination and larger-model controls (A10) are in place. I read the manuscript, figures,
tables, supplementary index and `results/statistics_v2.json`, and verified every headline number
against the committed results file. I did not run anything on the external or locked sets.

## Verification of the key claims (against results/statistics_v2.json)

All headline numbers trace correctly to the results file:
- 68/69 developmental receptors called R (0.986), 4.4% of generic, Fisher p 3.2e-89, Newcombe diff
  0.942 (0.879–0.954); 17/17 dual-function (E1). Verified.
- Architecture rule AUROC 0.994 vs generic; length 0.953; length-matched length AUROC 0.509; RF 0.822
  / SVM 0.585 / ESM2-35M 0.913 / ESM2-8M 0.914 / BLAST 0.948 vs developmental, cluster-disjoint (E2).
  Verified.
- E3 (26 immune / 59 developmental LRR, 11 clusters): BLAST cluster-disjoint obs 0.845, Holm p 0.006,
  drop-cluster-from-eval 0.776 (> null q95 0.728, a7_robust true); refit without the dominant cluster
  (13/24, 10 clusters) 0.609, perm p 0.259; random 0.804. RF 0.671 (p 0.323), SVM 0.718 (p 0.193),
  ESM2-8M 0.762 (p 0.130), ESM2-35M 0.794 (p 0.040, Holm 0.324); family size 12, n_robust 2 (BLAST
  both protocols). Verified; the previously-pending RF E3 row is now rendered and in Table 4.
- A10: ESM2-150M 0.729 (p 0.169), ESM2-650M 0.616 (p 0.696) cluster-disjoint, n_pass 0 (E3_big);
  contamination refit removing the 12 developmental receptors ≥40% to an immune positive leaves BLAST
  at 0.921 (E3_ndevfar) and 56/57 still called R. Verified.
- E5 crop developmental share among calls with a 40%-identity homolog: Arabidopsis 0.297, maize 0.370;
  surface-score AUROC imm-vs-dev 0.53–0.58; NLR rule returns 0 developmental-nearest. Verified.
- E6: dpc shuffle 434/540 identical P, absmax ΔP 0.086, 98.7% < 0.01; domain deletion leaves 91.7%
  (NLR 98.5%) called R; aa shuffle drops to 50.6%; domain-vs-control Wilcoxon p 1.3e-14 on 414
  proteins (409 NLR, 1 developmental). Verified.
- External: PRGminer 18/23 (<40% id); ESM2-35M 0.957, ESM2-8M 0.913, BLAST 0.000, length 0.304.
  Verified. Abstract is 348 words (within the 350 hard limit); Table 4 is complete.

The arithmetic and the results pipeline are sound. My concerns are about what the evidence can bear,
not about whether the numbers are what the authors say they are.

## Editorial judgement

**(1) Is the central claim adequately supported now?** Yes, for the definitional/negative core. That
sequence R-protein predictors — the released PRGminer and retrained composition, homology and ESM2
models — flag receptor/kinase architecture rather than demonstrated immune function is supported from
four independent directions that now all point the same way: PRGminer calls 68/69 developmental
receptors R (and its own Phase II scheme assigns 59/69 to receptor-kinase/RLP/lectin/LysM classes);
architecture and length alone match the learned models against generic negatives; within one
architecture no learned method (now including ESM2-150M and ESM2-650M) exceeds its within-subclass
permutation null cluster-disjoint; and the perturbation analysis makes the released call a near-function
of dipeptide composition. The A10 contamination control closes the most important prior objection
(that N_dev is cryptically immune). This is a genuinely rigorous, well-disclosed, reproducible paper.

**(2) What three real reviewers would most likely still demand.** (a) An ML/leakage methodologist:
reframe E3 — the one affirmative inferential result (BLAST 0.84) is confined to a single 48-protein
cluster, is rescued by a robustness criterion (A7) written after the value was known, and the honest
refit without that cluster (0.61, p 0.26) is effectively null; state the within-architecture result as
"no method, homology included, robustly separates the two classes cluster-disjoint" rather than leading
with 0.84. (b) A plant-immunity biologist: no wet-lab validation (real-reviewer pattern #25, 6/30), the
Arabidopsis-dominated labels (86% dev / 73% imm in E3; external set 23 proteins with no developmental
receptors), and the "developmental receptors are non-R" framing that rests on absence of an immune
annotation. (c) The criticised-tool developer (PRGminer/DREM): the title's "flag developmental receptors
as plant immune receptors" against a tool whose own class scheme defines R by architecture; the E6
encoding mismatch; the sub-sampled/4-config SVM; and the DREM preprint reporting a learned signal on a
larger labelled set. None of these is new — they are the residue after the fixable issues were fixed.

**(3) Remaining FATAL or MAJOR.** No FATAL: the data support the claims, nothing is fabricated, the
pipeline reproduces, and the limitations are stated. The remaining MAJOR issues (below) concern
calibration of the one affirmative claim, the normative recommendation versus the evidence base, and
novelty/positioning for this journal — not broken analysis.

**(4) Is the scope/framing honest?** Largely yes. The paper explicitly concedes PRGminer's Phase II
scheme is architecture-based, flags H1/H3 as checks of a shortcut rather than discoveries, reports the
dominant-cluster refit that removes its own affirmative signal, labels the non-blind A7 criterion as
non-blind, concedes the E6 encoding mismatch and demotes E6 to secondary, and cites the DREM preprint
against its own negative conclusion. This is unusually candid. The one place the framing outruns the
evidence is the title and parts of the abstract/Discussion, where the fragile E3 result and the
architecture-defines-R tautology deserve more calibration (R10-1, R10-3).

## Issues

### R10-1 (MAJOR) — The sole affirmative inferential result (E3 BLAST) is not robust and is led with anyway
Location: Abstract; Results "Within one architecture…"; Discussion ¶3; Figure 5; Table 4.
Evidence: BLAST cluster-disjoint 0.845 (Holm p 0.006) collapses to 0.609 (perm p 0.259) when the single
dominant 48-protein cluster is removed and every method refit (E3/E3_dropdom); that cluster holds 48 of
85 proteins and one seed-0 test fold is that cluster alone. The full-subset "robustness" that survives
(0.776 > null 0.728) is the A7 criterion, which the Methods concede was written after the BLAST value
and its cluster-removed value were known (not blind). So the one positive finding is confined to one
family and rests on a post-hoc rule.
Why it matters: a reader of the abstract takes "only BLAST homology… exceeded its permutation null" as a
positive discovery; the robust reading is that no method, homology included, separates immune from
developmental receptors cluster-disjoint once the dominant cluster is held out. Leading with 0.84
overstates the one affirmative claim in an otherwise negative paper.
Fix: Reframe E3 throughout as a null-dominated result — state the headline as the cluster-disjoint refit
(0.61) with the within-cluster 0.84 as a homology-within-a-family observation, and mark the A7 rescue as
non-blind wherever the 0.84 appears. needs_experiment: n.

### R10-2 (MAJOR) — Strong normative recommendation rests on absence-of-evidence labels and no experimental validation
Location: Abstract; Discussion "For users…"; Conclusion.
Evidence: N_dev is defined by the absence of an immune annotation, not by demonstrated lack of immune
function; the paper has no wet-lab validation (pattern #25). The recommendation ("predictions should be
treated as receptor inventories… prioritisation needs other evidence") is sound, but the supporting
claim that specific developmental receptors are non-R is epistemically weaker than the prose implies.
A10 (removing the 12 developmental receptors ≥40% to an immune positive; BLAST 0.92, 56/57 still R,
crop share 16–29%) materially strengthens this and should be promoted from the Limitations paragraph to
the Results, but it does not make absence of evidence into evidence of absence.
Why it matters: the dual-function class and known moonlighting (BAK1 among the immune positives for want
of a developmental annotation) mean the immune/developmental boundary is softer than a binary negative
set suggests; the recommendation should be calibrated to that.
Fix: Foreground A10 in Results; soften "developmental receptors are called R in error" to "receptors
whose only characterised function is developmental"; keep the inventory recommendation, which does not
depend on the hard labels. needs_experiment: n (A10 already run).

### R10-3 (MAJOR) — Novelty/positioning: the robust content largely restates PRGminer's documented design and known shortcut-learning
Location: Introduction; Discussion ¶2; Conclusion.
Evidence: H1 (developmental receptors called R) and H3 (architecture/length match learned models) are,
as the paper itself says, "largely… how the predictors' classes and the generic negatives are defined";
PRGminer's Phase II scheme already labels receptor-kinase/RLP/lectin/LysM families as resistance
classes; and the shortcut-learning/negative-set/homology-leakage literature the paper builds on
(Kapoor & Narayanan; Joeres; Sidorczuk; Bernett; Geirhos) is explicitly prior art. The one novel
inferential result (E3) is fragile (R10-1). The conceptual advance over "a known shortcut, now shown in
the plant R-gene domain, with a proteome-scale consequence" needs to be stated sharply, or the paper
reads as confirmatory.
Why it matters: incremental-novelty and missing-conceptual-advance are the single most common editorial
objection in the reference corpus (pattern #1, 9/30). For Frontiers in Plant Science a thorough
benchmark/negative-result paper is acceptable (pattern #4), but only if the actionable advance is
explicit.
Fix: State the specific, transferable contribution the field did not have before — the quantified
crop-proteome developmental share (24–37%), the demonstration that the score cannot separate the two
(AUROC 0.52–0.58), and the three concrete developer checks — as the advance, and concede the H1/H3
definitional results as framing. needs_experiment: n.

### R10-4 (MODERATE) — E6 perturbation is mis-specified relative to its pre-registration and NLR-dominated, yet cited as causal in Discussion
Location: Methods "Attribution by input perturbation"; Results "What the released model reads…";
Discussion ¶3; Figure 8.
Evidence: the "dipeptide-preserving" shuffle preserves overlapping adjacent pairs, but PRGminer's DPC
uses non-overlapping counts, so the pre-registered strict-invariance criterion failed (only ~1% keep an
identical encoding; 102/536 scores changed) and was re-described as "near-invariance"; the
domain-vs-control comparison is 409 NLR / 1 developmental receptor, so it cannot speak to the
developmental receptors that are the paper's focus. The authors now concede both points and demote E6 to
secondary.
Why it matters: the Discussion still uses E6 to call the architecture basis "causal rather than
correlational"; that inference is carried almost entirely by NLRs and by a shuffle that does not hold
the real input constant.
Fix: Keep E6 as a secondary NLR-specific observation; do not let it carry the developmental-receptor
conclusion, which rests on the benchmark comparisons. needs_experiment: n.

### R10-5 (MODERATE) — Generalisation claims rest on taxonomically narrow and thin data
Location: Methods "Identity clusters… external set"; Results "Generalisation to distant R genes";
Limitations items 7–8.
Evidence: 86% of developmental and 73% of immune E3 LRR receptors are Arabidopsis (arabidopsis_frac),
so the within-architecture test is close to an Arabidopsis-only contrast; the external set is 23
proteins with no developmental receptors, so it tests architecture detection only. The paper states
this, but the abstract's "architecture-sensitive embeddings recovered most (96%)" and the within-family
homology story are presented with more confidence than 23 proteins / one species support.
Why it matters: patterns #7 (taxonomic bias, 5/30) and #23/#26 (small/under-powered, OOD). A held-out-
species evaluation is not possible with current labels, which is itself the ceiling to state.
Fix: Attach the species/n caveat to each generalisation sentence in the abstract and Results, not only
to Limitations. needs_experiment: n.

### R10-6 (MODERATE) — The prPred-style SVM is handicapped, inviting a "composition models are weak" misread
Location: Methods "Predictors"; Results "Generic negatives…" and E3; Table 3.
Evidence: the SVM was trained on all positives but only a 2,000-protein generic-negative subsample with
a 4-configuration grid, while every other method used all negatives; its N_dev AUROC (0.585) is the
lowest composition result and sits beside fairer methods without a same-row flag in the figures.
Why it matters: a reader infers composition features are weak, but the weakest was also the most
constrained; the conclusion actually rests on the RF and ESM2 (which also fail E3), so this is not
fatal, but it is an unfair presentation (pattern #17).
Fix: Flag the SVM's reduced budget at every figure/table where its absolute value appears, or drop its
absolute value from cross-method comparisons. needs_experiment: n.

### R10-7 (MODERATE) — The "learned features add nothing beyond homology" conclusion is label-limited and a competing preprint reports otherwise
Location: Abstract; Results E3; Discussion ¶3.
Evidence: the minimum detectable AUROC with these labels is 0.71–0.79, so a weaker learned signal
cannot be excluded; A10 extends the negative to ESM2-650M, which strengthens it, but DREM (Dublino et
al. 2026a, preprint) reports a learned signal on a larger labelled set, which the paper cites against
itself.
Why it matters: the negative conclusion is the paper's most contestable inferential claim and is bounded
by power, not by evidence of true absence.
Fix: State the power ceiling and the DREM caveat in the abstract/Discussion as the key open question,
not only in the body; phrase as "no learned signal is detectable with the receptors labelled today."
needs_experiment: n.

### R10-8 (MINOR) — Permutation-null tuning asymmetry inflates nominal learned-method significance
Location: Methods E3; Table 4.
Evidence: observed E3 AUROCs use nested tuning (best of 4 configs) while the null refits the first grid
configuration only; this biases learned methods' observed values above their nulls (e.g. ESM2-35M
nominal p 0.04). BLAST is untuned and unaffected. The direction is conservative for the paper's negative
conclusion but should be disclosed.
Fix: One sentence in Methods noting the asymmetry and that it is conservative for the negative result.
needs_experiment: n.

### R10-9 (MINOR) — Title slightly overclaims against a tool whose own scheme defines R by architecture
Location: Title; Abstract.
Evidence: "flag developmental receptors as plant immune receptors" reads as an error claim; the paper's
own point is that PRGminer's "R gene" label denotes receptor architecture, which users misread as immune
function. "as resistance genes" or "as resistance-gene candidates" would match the argument.
Fix: Adjust the title/abstract verb to match the inventory framing. needs_experiment: n.

## real_reviewer_patterns.md coverage (editorial cross-check)
Covered well by the manuscript: #10 leakage (cluster-disjoint at 30%, honestly imperfect), #15 simple
baselines (BLAST/Pfam/length all present), #11 identity-stratified (40/60/90%), #13 PLM pretraining
caveat stated, #6/#8 negatives and prevalence (length-matched tier + prevalence ceiling), #31–#33
reproducibility (single command, pinned versions, logged accesses, machine-inserted numbers), #20 error
bars/bootstrap/seeds, #19 ablations. Residual exposure maps to: #1 novelty (R10-3), #25 no wet-lab +
#5/#6 label provenance (R10-2), #7 taxonomic bias + #23/#26 power (R10-5), #17 like-for-like (R10-6),
#34 overclaim (R10-1, R10-9). This is a favourable coverage profile; the open items are the hard,
partly label-limited ones rather than missing controls.

## Why not more MAJOR issues
I report 3 MAJOR + 4 MODERATE + 2 MINOR (7 MAJOR+MODERATE). The prior cycles' MAJORs are resolved in
this version: the contamination objection (A10), the larger-PLM objection (ESM2-150M/650M), the missing
cost/timing outcomes (Supplementary Table S9 + the embedding-cost statement), the over-length abstract
(now 348 words), and the E3 Holm-family inconsistency and missing RF row (family of 12, RF row rendered).
What remains cannot be closed by another CPU run: the E3 affirmative result is intrinsically fragile and
label-limited, there is no new biology, and the novelty is definitional. I did not invent further issues
because the analysis is correct, reproducible and candidly hedged; the remaining objections are about
calibration and positioning, which is where a fair referee should press.

## Scores (1–10)
- Novelty: 5 — valuable, well-executed re-evaluation, but the robust content largely restates PRGminer's
  documented design and known shortcut-learning; the one novel inferential result is fragile.
- Rigour: 7 — strong protocol, honest disclosure, contamination and larger-model controls now in; docked
  for the non-blind A7 rescue of the single affirmative claim and the mis-specified E6.
- Statistics: 7 — permutation nulls, Holm families, cluster bootstrap, within-fold tier AUROCs; docked
  for the post-hoc robustness criterion and the null-tuning asymmetry (R10-8).
- Reproducibility: 9 — single-command reproduction, checksums, pinned versions, logged test access,
  machine-inserted and auto-checked numbers; exemplary.
- Clarity: 6 — dense four-way narrative (architecture generalises / homology doesn't / learned adds
  nothing / homology separates within a family), well-hedged but hard to hold; title overreaches.
- Journal fit: 7 — appropriate for Frontiers in Plant Science (Plant Bioinformatics) as a thorough,
  actionable benchmark/negative-result paper, conditional on the novelty framing (R10-3).

## Recommendation: Major revision
The core finding is sound, reproducible and honestly presented, and the prior round's blocking issues
are fixed. Revision should recalibrate the one affirmative claim (E3) to its robust, null-dominated
reading, promote the A10 control and soften the "non-R" label framing, sharpen the conceptual advance,
and demote E6 and the SVM comparison to their proper weight. None of this requires new experiments; with
these framing and emphasis changes I would expect the paper to converge to acceptance.
