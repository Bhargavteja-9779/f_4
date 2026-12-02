# Review R13 — Busy-reader test

Manuscript: *The PRGminer resistance-protein predictor and retrained sequence classifiers flag developmental receptor kinases as plant immune receptors*
Target: Frontiers in Plant Science
Round: R13 (busy reader — title, abstract, figures + captions, table captions, Introduction contribution paragraph read first; full text read only afterwards for comparison)

---

## Part 1 — Busy-reader summary (written before reading Methods/Results/Discussion)

**What the paper claims (main finding).** Published sequence-based predictors of plant disease-resistance (R) proteins report near-perfect accuracy, but they recognise *protein architecture and length*, not demonstrated immune function. The released PRGminer model, run unchanged, labels receptors as R proteins whether or not they act in immunity.

**Evidence, as I understood it from the abstract/figures/captions:**
- PRGminer called 68/69 developmental receptors (98.6%, 95% CI 92.2–99.7%) R proteins — including the brassinosteroid receptor BRI1 and the meristem receptor CLAVATA1 — versus only 4.4% of generic proteins (Figure 2). All 17/17 dual-function receptors were also called R.
- On the Arabidopsis proteome it called 705/729 receptor-architecture proteins R (Figure 6).
- Against generic proteins, a domain-architecture rule alone gave AUROC 0.99 and protein length alone 0.95; learned predictors "added little" (Figure 3A, Figure 4).
- Within leucine-rich-repeat receptors (26 immune vs 59 developmental), only BLAST homology transfer beat its permutation null after Holm correction (AUROC 0.84, p 0.005), but the signal came from the single largest 30%-identity cluster (48 receptors); refitted without it, it fell to 0.61 (p 0.26). No learned feature set passed (Figure 5, Table 4).
- On novel R genes (<40% identity) homology recovered none, while architecture-sensitive ESM2 embeddings recovered 96% — so architecture detection generalises to distant R genes but homology transfer does not (Table 6).
- On five crop proteomes PRGminer called 22,595 proteins R; of calls with a characterised homolog (≥40% identity), 24–37% were nearest a developmental receptor, and (exploratory) the score did not separate immune- from developmental-nearest calls (AUROC 0.52–0.58) (Figure 7, Table 5).

**Scope.** Plant R-protein predictors evaluated through one released tool (PRGminer) plus retrained re-implementations of published feature/classifier designs, ESM2 embeddings, and homology/architecture baselines; benchmark proteins with experimental functional labels; six plant proteomes.

**Limits (as stated).** The main limitation is the small number of receptors with experimental functional labels; the within-architecture test rests on few clusters.

**Bottom line a busy reader takes away:** Outputs of these predictors are receptor/kinase inventories, not evidence of immune function; candidate R-gene lists are contaminated with developmental receptors, and no evaluated method adds immune-vs-developmental discrimination that generalises.

---

## Part 2 — Comparison with the full manuscript

Overall the abstract and captions are unusually faithful to the body: the headline numbers (98.6%, 4.4%, 705/729, 0.99/0.95, 0.84→0.61, 96%, 22,595, 24–37%, 0.52–0.58) all reproduce exactly in Results. The mismatches below are mostly presentation/omission rather than contradiction, with one figure-vs-text mismatch I rate MAJOR.

### Issues

**R13-1 — MAJOR — Figure 5 does not show the headline sensitivity result and its cross suggests a milder conclusion.**
*Location:* Figure 5 + caption vs Abstract and Results §"Within one architecture…".
*Evidence:* The abstract's key robustness claim is that BLAST, refitted without the dominant cluster, "fell to 0.61 (p 0.26)" — i.e. became non-significant. Figure 5, the figure a busy reader uses for this result, does not contain 0.61 at all. Its BLAST "drop dominant cluster" cross sits at ~0.78, which is the AUROC with the cluster's proteins removed *from the evaluation only* (0.776, cluster members still available as training neighbours), not the refit. A reader who compares Figure 5 to the abstract sees the BLAST point barely move (0.84→0.78, still right of chance and near its null band) and would conclude the signal is robust, the opposite of the abstract's point. The caption distinguishes the two ("crosses give the same AUROC with the largest identity cluster's proteins removed from the evaluation"), but the decisive 0.61 refit is absent from the figure.
*Fix:* Add the refit-without-cluster BLAST value (0.61, cluster-disjoint) to Figure 5 — e.g. a third marker or a second panel — so the figure carries the result the abstract leads with; or state explicitly in the caption that the crosses are NOT the refit and that the refit value is 0.61 (Table 4).

**R13-2 — MODERATE — Abstract/title generalise to "these tools" while only one tool was run as released.**
*Location:* Abstract final sentences ("Predictions from these tools are therefore receptor inventories"); title.
*Evidence:* Only the released PRGminer was run unchanged; prPred, prPred-DRLF, PlantDRPpred, DREM and others were re-implemented or not evaluated (Methods §Predictors: "our statements about released tools therefore rest on PRGminer"). A busy reader takes "these tools" as the whole published class. The body is careful ("published-style", re-implementations), but the abstract's closing generalisation outruns what the abstract itself discloses.
*Fix:* In the abstract, make the released-vs-reimplemented distinction explicit in the closing claim (e.g. "the released PRGminer model and re-implementations of published designs").

**R13-3 — MODERATE — Abstract omits that a large share of calls are not receptors/kinases.**
*Location:* Abstract ("called 705 of 729 receptor-architecture proteins") vs Figure 6 caption and Results.
*Evidence:* The "receptor inventory" claim rests partly on the fact that 674/1,855 Arabidopsis calls (36%) fall on proteins with neither receptor nor kinase architecture (Figure 6B caption; Results §Consequences). The abstract reports only the high sensitivity on receptor-architecture proteins (705/729), which reads as "it finds receptors well" and omits the sizeable non-receptor tail that is central to the base-rate/precision argument. This is selective emphasis, not contradiction.
*Fix:* Add one clause to the abstract on the non-receptor tail / low achievable precision at realistic R-gene prevalence (the manuscript's "≤15% at 1% prevalence" point).

**R13-4 — MINOR — Method-label acronyms in Figure 3/5 are undefined in the captions.**
*Location:* Figure 3 and Figure 5 axis labels ("CKSAAP-SVM", "AAC/DPC-RF", "BLAST-NN"); captions.
*Evidence:* A reader restricted to figures + captions cannot decode CKSAAP (k-spaced amino-acid-pair composition), AAC/DPC (amino-acid / dipeptide composition) or BLAST-NN; none are expanded in the captions or the abstract. ESM2 and AUROC are handled; these method labels are not.
*Fix:* Expand the method abbreviations once in the Figure 3 caption.

**R13-5 — MINOR — Title says "developmental receptor kinases" but the developmental/dual set includes receptor-like proteins (RLPs), not only kinases.**
*Location:* Title vs Methods §Negative tiers / §Immune-vs-developmental (59 developmental = LRR-RLK and LRR-RLP).
*Evidence:* The within-architecture contrast and the N_dev set include LRR-RLPs, which lack a kinase domain. The title's "receptor kinases" slightly narrows the actual developmental class a busy reader is told about in the captions (Figure 1: "Developmental receptors").
*Fix:* Consider "developmental receptors" in the title, or accept the minor imprecision.

**R13-6 — MINOR — Figure 2 x-axis tick labels overlap/run together.**
*Location:* Figure 2 (figures/fig2_prgminer.png).
*Evidence:* Rendered labels read "ImmuneDevelopmental" and "GenericLength-matched" with no separation; a busy reader scanning the figure cannot cleanly attribute bars to sets without the caption.
*Fix:* Rotate or wrap the category labels so each bar's label is legible on its own.

---

## Scores (1–10)

| Criterion | Score |
|---|---|
| Novelty | 7 |
| Rigour | 8 |
| Statistics | 8 |
| Reproducibility | 9 |
| Clarity | 7 |
| Journal fit | 8 |

## Recommendation

**Minor revision.** The abstract, figures and captions are substantially faithful to the body — a busy reader comes away with essentially the correct claim, evidence, scope and limits. One material mismatch must be fixed (R13-1: Figure 5 omits the decisive refit-to-0.61 result and its cross invites the opposite conclusion), together with the two moderate presentation issues (R13-2 scope of "these tools"; R13-3 the non-receptor call tail missing from the abstract). None requires new experiments.
