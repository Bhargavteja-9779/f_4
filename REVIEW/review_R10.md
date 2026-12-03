# Review R10 — Associate Editor synthesis (round 3)

**Manuscript:** "The PRGminer resistance-protein predictor and retrained sequence classifiers flag developmental receptors as plant immune receptors"
**Journal/section as handled:** Frontiers in Plant Science, Sec. Plant Breeding (Associate Editor assessment)
**Reviewer role:** R10 — synthesise all prior concerns; judge survival at this journal/section; forecast what three real reviewers would demand.
**Stance:** reject unless the paper proves otherwise. I read the current manuscript, figures, tables, supplementary file list, the repository (`results/statistics_v2.json`, `results/audit/`, `experiments/PREREGISTRATION.md` via its summaries in the text, `journal_selection/`), the reviewer-pattern catalogue, and the issue tracker (`REVIEW/issues.csv`) — but I re-verified every judgement against the manuscript and the committed statistics file rather than trusting any "closed" status. Pending items ignored as instructed: the random-forest E3 number (`[[MISSING]]`) and the ESM2-150M/650M E3 results of A10 item 1.

---

## 1. Summary of what the paper actually establishes

The manuscript makes one genuinely useful point and several that are true by construction.

- **Useful and sound:** published-style R-protein predictors, and the released PRGminer model, flag *receptor/kinase architecture*, not demonstrated immune function. PRGminer calls 68/69 developmental receptors R (98.6%), including BRI1 and CLAVATA1, versus 4.4% of generic proteins; a domain rule (AUROC 0.994) and log-length (0.95) match the learned models against generic negatives; perturbing the released model shows its call tracks bulk composition, surviving NB-ARC deletion. These are correct and worth stating.
- **But largely tautological:** H1 (developmental receptors called R), H2 (composition loses AUROC from generic to receptor negatives) and H3 (a domain rule/BLAST matches learned models) follow directly from how PRGminer's own Phase II class scheme is defined (it labels NLR/RLK/RLP/kinase architectures as resistance classes) and from how the negative tiers are built. The manuscript now concedes this in the body (l81, l87), which is honest but hollows out the novelty.
- **The one affirmative, non-tautological result does not hold up.** The within-architecture test (E3) — can any method separate immune from developmental LRR receptors? — yields exactly one positive: BLAST homology, AUROC 0.845. Removing the single dominant 48-of-85-protein cluster drops it to 0.609 (permutation p 0.259, not significant). The A7 criterion that "saves" it (0.776 > null 0.728 with the cluster removed only from *evaluation*, members retained as training neighbours) was, by the authors' own admission, written after the answer was known (non-blind). So the paper's sole affirmative discovery is confined to one sequence cluster and is best read as residual homology leakage, not a generalisable signal.

Net: a competent, honest, pre-registered critique whose negative claims are mostly definitional and whose one positive claim collapses under its own sensitivity analysis. That is a real but modest contribution.

## 2. Decision letter (as the AE would write it)

> Dear Authors,
>
> Your manuscript has been assessed by the handling editor and against the detailed records of the prior review rounds. I thank you for an unusually transparent submission: the pre-registration, the committed results file, the deviation log and the frank disclosure of residual cross-fold homology are all above the norm for this journal.
>
> I am, however, unable to accept the manuscript in its present form, and in the Plant Breeding section I cannot advance it at all. Three points drive this.
>
> First, **section fit.** As written this is a bioinformatics re-evaluation of sequence-based predictors. It contains no breeding material, no multi-environment trial data, no genomic-selection or GBLUP comparison, and no line-advancement or germplasm decision. Your own cover letter in fact names the Plant Bioinformatics section. The paper should be transferred to Plant Bioinformatics (or Plant–Pathogen Interactions); it does not meet the Plant Breeding section's scope.
>
> Second, and more fundamentally, **the balance of novel findings.** The paper's affirmative contributions (H1–H3, E2) follow from the published label scheme and the negative-set construction, as you now concede in the text. The single result that is not definitional — that BLAST homology distinguishes immune from developmental LRR receptors — does not survive removal of the one dominant cluster, and the robustness criterion that preserves it was fixed after the result was known. The central interpretive claim, that *learned features add nothing beyond homology*, is absence of evidence from a contrast of ~85 proteins in 11 clusters with a minimum detectable AUROC of 0.71–0.79, 86% of them from a single species. These are not yet conclusions the data can carry; they are strong hypotheses.
>
> Third, **readiness and compliance.** The manuscript still contains author, affiliation, corresponding-author, CRediT, funding, repository-URL and DOI placeholders, and lacks the first-page statement of word count and figure/table numbers that Frontiers requires. The data-availability statement points to a repository that does not yet exist. In its current state the manuscript would not clear initial technical validation.
>
> I therefore return the manuscript for **major revision with transfer to the appropriate section.** The experiments I and the reviewers consider necessary are listed below; two require new computation.
>
> Sincerely, Associate Editor, Frontiers in Plant Science

## 3. Three-reviewer forecast (what real referees at this journal would most likely demand)

**Reviewer A — ML-benchmark / leakage specialist (cf. patterns R19, R27, R2, R24).** Will accept the architecture-shortcut framing but attack the inference: (i) the E3 significant result is one cluster, so "homology separates immune from developmental" is a within-cluster statement, not a finding; demand the drop-dominant-cluster refit be the *primary* result, not a sensitivity analysis. (ii) Holm family is stated as 10 tests but six methods are tabulated — fix the family and recompute. (iii) "learned features add nothing" is absence of evidence at MDE 0.71–0.79; demand this be reframed throughout, including Title/Abstract. (iv) Will ask for the larger ESM2 models (150M/650M) before any "learned features add nothing" claim — which you have pre-registered (A10) but not yet reported. **Likely call: major revision, bordering reject if the affirmative result is not down-weighted.**

**Reviewer B — plant immunity / R-gene biologist (cf. R11, R15, R18).** Will note that PRGminer's Phase II scheme openly labels receptor architecture as resistance classes, so "flagging BRI1 as R" is on-spec behaviour, not a failure of immune discrimination — the Title overclaims. Will object that the conclusion is generalised from one released tool to "predictors," and that DREM (which reportedly shows a non-homology signal on a larger set) is only cited. Will press on the Arabidopsis/single-species dominance (86%) and demand a held-out-species or broader-taxon contrast before any claim about the ceiling of learned discrimination. **Likely call: major revision.**

**Reviewer C — bioinformatics methods / reproducibility referee (cf. R4, R20, R25).** Will praise reproducibility but flag: unresolved placeholders and no deposited repository; the two irreconcilable Arabidopsis proteomes (28,880 vs 27,329); E6's failed-then-softened invariance criterion and its NLR-only control (409/414 NLRs, 1 developmental); the non-overlapping vs overlapping dipeptide mismatch in the shuffle; out-of-order supplements and non-uniform references; and the pending RF E3 number. Will want competing released tools (PlantDRPpred release, prPred server) actually run, not re-implemented. **Likely call: major revision.**

No forecast reviewer would recommend outright accept or minor revision; none would, on the architecture-shortcut core alone, recommend hard reject. The consensus is **major revision**, conditional on down-weighting the affirmative E3 claim and the section transfer.

## 4. Ranked list of issues most likely to cause rejection

1. **Collapse of the only affirmative result (R10-2).** If reviewers see that the headline positive finding is one cluster and the rescue criterion is non-blind, the paper's claim to a discovery evaporates and it becomes "a critique that mostly restates the RGA concept and PRGminer's own documentation." This is the single greatest rejection risk.
2. **Section/scope mismatch (R10-1).** In the Plant Breeding section this is a desk-level problem; even after transfer, a bioinformatics section will still ask what is novel beyond the established shortcut-learning and resistance-gene-analogue literature.
3. **Overreach of the negative claim from an underpowered, single-species contrast (R10-3).** "Learned features add nothing beyond homology" stated as near-fact from 11 clusters at MDE 0.71–0.79 invites reject-on-overclaim; must be reframed as inconclusive.
4. **Generalisation from n=1 released tool to "predictors" (R10-6), with current competitors (DREM) uncited-as-run.** A reviewer who knows DREM reports a learned signal will read the Title as refuted by newer work.
5. **Submission-readiness/compliance (R10-5).** Placeholders, missing first-page statement, non-existent repository — fails initial technical validation and signals the paper was sent before it was finished.
6. **Statistical bookkeeping around the one significant p (R10-4):** Holm family of 10 vs six tabulated methods; p at/near the permutation floor; p=0.259 on the robust refit.

Issues 1–4 are the ones that decide the paper. 5–6 are fixable but corrosive to reviewer confidence.

## 5. Scores (1–10)

| Criterion | Score | Basis |
|---|---|---|
| Novelty | 4 | Architecture-shortcut point is useful but the affirmative result collapses; RGA concept and shortcut-learning already established; one released tool. |
| Rigour | 5 | Pre-registration, honest disclosure of leakage — but underpowered central test and a non-blind rescue criterion (A7). |
| Statistics | 4 | Holm family inconsistency, p at floor, single dominant cluster, absence-of-evidence framed as finding, history of pseudo-replication. |
| Reproducibility | 6 | run_all.py, pinned versions, committed results file and decision rules — strong; undercut by placeholder repo, pending RF number, unreported pre-registered A10 models. |
| Clarity | 5 | Dense 348-word abstract, very long Results sentences, Arabidopsis proteome clash, out-of-order supplements. |
| Journal fit | 3 | Out of section as routed (Plant Breeding); a methods critique with no breeding content. |

## 6. Recommendation

**Reject for the Plant Breeding section; transfer to Plant Bioinformatics with Major Revision.** The work is honest and the architecture-shortcut message is worth publishing, but in its current section it is out of scope, and in any section it must (a) make the drop-dominant-cluster refit the primary E3 result and retitle/reframe accordingly, (b) report the pre-registered larger-ESM2 (150M/650M) contrast before any "learned features add nothing" claim, (c) run at least one additional released competitor and temper generalisation to "predictors," (d) fix the Holm family, the Arabidopsis proteome discrepancy and the E6 framing, and (e) complete all placeholders and the first-page statement and deposit the repository. If (a)–(c) do not change the conclusions, the paper is publishable as a careful negative/benchmark study; if they do, it needs rewriting around the new result.

### Why I do not report more than the ~10 MAJOR/MODERATE issues above
The earlier label-contamination, dual-function-routing, tier-pooling and permutation-count problems raised in rounds 0–4 are genuinely addressed in the current text and statistics file (verified: within-fold tier AUROCs, 2,000 permutations, dual-function class held out, NOT/IEP annotations excluded, 348-word abstract). I did not re-raise them. The remaining substantive concerns cluster on three load-bearing points — the collapse of the one affirmative result, the under-power of the central contrast, and the generalisation from one tool — plus compliance and presentation. I found no additional FATAL-level methodological error beyond the non-blind rescue of a cluster-confined result, which I have rated MAJOR rather than FATAL because the authors disclose the dependence themselves.
