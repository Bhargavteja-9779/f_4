# Review R07 — Competing-researcher review (role: developer of a criticised predictor, e.g. PRGminer/DREM)

Manuscript: "The PRGminer resistance-protein predictor and retrained sequence classifiers flag developmental receptors as plant immune receptors." Target: Frontiers in Plant Science.

## Summary of stance
The paper is unusually transparent, well-engineered and (for a negative paper) fair: it reports both protocols, nested tuning, permutation nulls, Holm correction, a dominant-cluster refit, and it pre-empts several of my objections (dual-function class, BAK1 caveat, minimum-detectable-effect, DREM preprint). I do not dispute the two robust, essentially definitional findings (H1: PRGminer calls receptor-architecture proteins R; the architecture/length shortcut against generic negatives). My job is to show that the *negative conclusions that go beyond those definitional facts* — "learned features add nothing beyond homology," "the call is a readout of composition, not immune function," and the crop-proteome "developmental contamination" story — rest on choices that disadvantage the tools under test and are not fully controlled. Below, each issue names the exact control and says whether the manuscript already has it.

Recommendation: **Major revision** (the core shortcut findings survive; the inferential and mechanistic over-reach does not, and two fairness controls are feasible on CPU and missing).

---

## FATAL
None. The headline definitional claims (H1, H3, architecture/length shortcut) are correct and adequately evidenced; nothing here rises to a reject-outright flaw.

---

## MAJOR

### R07-1 (MAJOR) The negative set is "absence of evidence," not proven non-immune; calling N_dev "R" may be correct, not an error.
Location: Methods "Negative tiers"; Results "The released PRGminer model…"; Discussion limitation 1/8.
Evidence: N_dev = plant receptors with an experimental *developmental* GO term and "no defence or immunity annotation at any evidence level" (Methods). GO annotation is radically incomplete; absence of a defence annotation does not establish absence of immune function. The authors concede the point themselves — BAK1 (a bona fide immune co-receptor) sits in the *immune* positives only "for want of a qualifying developmental annotation," and many LRR-RLKs (SOBIR1, SERKs, several MIKs) act in both. The entire premise — that a predictor calling BRI1/CLV1 "R" has made an error of immune discrimination — is undercut if an unknown fraction of N_dev in fact have immune roles that are simply unannotated.
Why it matters: this is the load-bearing assumption of the title, the proteome "contamination" claim and the E3 contrast. If N_dev is partly cryptically immune, the "98.6% false-positive" framing and the "24–37% developmental" crop figure are both inflated.
Exact control (feasible on CPU, data in repo): (a) report, per N_dev protein, whether it carries *any* electronic/predicted (IEA/ISS) immunity annotation and its best BLAST identity/bitscore to the immune positives; (b) sensitivity re-run of E1/E3/E5 after removing N_dev members within, say, 40% identity of any immune positive, to show the result is not driven by cryptically immune neighbours. The `ndev_in_prgdb.json` audit (0 N_dev at ≥90% id to PRGdb refs) addresses *memorisation* but not *cryptic immune function*, which is a different claim.
Already in manuscript? Partially (D_dual split, BAK1 caveat, PRGdb audit); the direct contamination control (a)/(b) is **not** present. needs_experiment: y.

### R07-2 (MAJOR) The "learned features add nothing beyond homology" conclusion is tested only with the two smallest ESM2 models and is under-powered by design.
Location: Methods "Predictors" / "Immune versus developmental receptors"; Results §"Within one architecture…"; Table 4; Discussion ¶2.
Evidence: the only PLMs evaluated are ESM2-8M and ESM2-35M (`features.py`), the two smallest checkpoints. The decisive within-architecture test has 26 immune + 59 developmental proteins in 11 clusters, with a minimum detectable AUROC of 0.71–0.79 (Table 4 null_q95). The paper's own conclusion is "no learned feature set passed," but with a MDE that high and models that small, this is absence of evidence, not evidence of absence. As the developer of a competing model, my first rebuttal is that a stronger representation carries the immune signal — and the authors half-concede this by citing the DREM preprint "reports one on a larger labelled set."
Why it matters: "learned sequence features add nothing measurable beyond homology" is one of only two novel inferential claims in the paper (the other, E3-BLAST, is fragile — see R07-3). It is stated for PLMs in general but tested only for ≤35M-parameter ESM2.
Exact control (feasible on CPU): embed the **85-protein** E3 subset (and, more slowly, the E2 sets) with a larger ESM2 checkpoint (150M or 650M). 85 sequences through esm2_t33_650M on CPU/15 GB is minutes, and `features.esm_embed` already supports arbitrary checkpoints; rerun E3 with it under the same permutation null. If even 650M fails to exceed the null, the claim is far stronger; if it passes, the headline is wrong.
Already in manuscript? **No** — only 8M/35M. needs_experiment: y.

### R07-3 (MAJOR) The one affirmative inferential result (E3 homology signal) collapses to a single cluster, and the robustness criterion that "saves" it was written after the result was known.
Location: Methods "Immune versus developmental receptors" (amendments A7/A8); Results §"Within one architecture…"; Table 4; Supplementary Table S5.
Evidence: BLAST is the only method above its null (obs 0.845, Holm p 0.005), but refitted without the dominant 48-protein cluster it falls to 0.609 (p 0.259; `E3_dropdom`). The A7 "robustness condition" that BLAST passes (0.776 > 0.728) only removes the cluster's *predictions* while keeping its members as training neighbours; the honest refit (A8) removes the signal. Amendment A7 was, by the authors' own dating, "written after the BLAST estimate and its value without that cluster were known" — i.e. the passing criterion was chosen with knowledge of the answer.
Why it matters: the paper simultaneously advances "homology separates immune from developmental within a family" (positive) and "no method generalises" (negative). The positive half rests on one Arabidopsis-heavy cluster and a non-blind criterion; under the blind refit there is no within-architecture signal at all. This should be stated as the primary E3 outcome, not the A7 verdict.
Exact control: already computed (A8 refit) — the fix is interpretive: report the drop-dominant refit (0.61, n.s.) as the primary E3 result and label the A7 verdict as what it is (post-hoc, non-blind). No new experiment needed beyond re-framing; the power limitation (R07-2) compounds it.
Already in manuscript? The numbers are present and the non-blindness is disclosed, but the Results/Abstract lead with the 0.84 figure. needs_experiment: n.

---

## MODERATE

### R07-4 (MODERATE) The prPred-style SVM is handicapped relative to the other methods (sub-sampled negatives + a 4-point grid), so its poor N_dev AUROC (0.585) is not a fair test of composition models.
Location: Methods "Predictors" (amendment A5); `e2v2.py` lines 64–66; `models.GRIDS`.
Evidence: the CKSAAP SVM trains on a fixed 2,000-negative subsample while every other method uses all ~9,567 (`e2v2.py`); the v2 grid is 4 configs (C∈{1,10}, γ∈{scale,1e-4}), down from 8 in `GRIDS_V1`. The original prPred used feature selection and a wider search. Its N_dev AUROC (0.585) is reported alongside ESM2 (0.913) and RF (0.822) as if like-for-like (pattern #17: unequal tuning/parameter budgets).
Why it matters: a reader infers "composition models are weak," but the weakest composition model was also the most constrained. The conclusions do not rest on the SVM (RF and ESM2 are the strong learned methods and also fail E3), so this is MODERATE, not fatal — but it is an unfair comparison as presented.
Exact control: retrain the SVM on all generic negatives with the 8-config `GRIDS_V1` grid (CPU-feasible; the code path exists) and report it, or explicitly flag the SVM as compute-limited wherever its AUROC appears. needs_experiment: y (small).

### R07-5 (MODERATE) The E6 "dipeptide-preserving" shuffle preserves the *overlapping* adjacent-dipeptide multiset, but PRGminer's actual DPC feature is *non-overlapping* (`str.count`), so the invariance test does not hold the model's real input constant — which is why the pre-registered exact-invariance criterion failed.
Location: Methods "Attribution by input perturbation"; `e6.py` `eulerian_dipeptide_shuffle`; released `PRGminer/utils.py` `DPC` (`dp_count = seq.count(dp)`).
Evidence: `e6.py` preserves the de Bruijn edge multiset (overlapping adjacent pairs) via an Eulerian trail. PRGminer computes DPC as `seq.count(dipeptide)/(N-1)*100` — Python `str.count` is **non-overlapping** (e.g. "AAAA".count("AA")=2, not 3). A reordering that preserves overlapping pairs does **not** preserve non-overlapping counts for homopolymer runs and self-overlapping pairs. This is precisely why 102 of 536 realisable shuffles changed the score (`dpc_exact0`=434; `dpc_dP_absmax`=0.086), breaching the pre-registered failure criterion ("withdraw the invariance claim if any ΔP > 0.01"), which the manuscript then re-describes as "near-invariance."
Why it matters: the mechanistic centrepiece ("the call is an exact/near function of the dipeptide composition PRGminer reads") is built on a shuffle that does not actually hold PRGminer's features fixed. The empirical near-invariance may still hold, but the stated justification is incorrect and the pre-registered criterion was in fact met (falsified) and then softened.
Exact control (trivial, CPU): either (a) implement the shuffle to preserve the exact *non-overlapping* `str.count` DPC vector PRGminer uses, or (b) report that PRGminer's DPC is non-overlapping, explain the residual ΔP as the overlap discrepancy, and drop the "exact" language. needs_experiment: y (trivial).

### R07-6 (MODERATE) The E6 domain-deletion claim is understated: the authors' own paired test shows the architecture domain carries significantly more signal than a control, and 126/540 "length-matched controls" were null (no deletion).
Location: Methods/Results §"What the released model reads"; Table 7; `E6` stats; `e6.py` `control_segment`.
Evidence: deleting the defining domains drops mean probability 0.991→0.911 vs the control's 0.991→0.947, and the paired Wilcoxon is p=1.3e-14 (`del_domain_vs_control_wilcoxon_p`) — i.e. domain deletion lowers the R-call *significantly more* than a length-matched segment. The text says domain deletion "barely changed the output, essentially as when a length-matched non-domain segment was removed." Separately, `ctrl_fail`=126: for 126 proteins no non-domain control window existed, so `del_ctrl`=original (unperturbed), biasing the control toward "unchanged."
Why it matters: "the call does not localise to the immune domain" is contradicted, in direction and significance, by the authors' own statistic — the domain does carry measurable, significant signal beyond a random segment, even if the effect is modest. The 126 null controls further weaken the comparison.
Exact control: report the effect size and significance honestly (domain deletion > control, p<1e-13), restrict the paired test to the 414 proteins with a genuine control (already done: n_ctl=414) and state that 126 lacked one, and soften "does not localise to the immune domain." needs_experiment: n (re-wording) / y (optional improved control construction).

### R07-7 (MODERATE) Title/abstract overclaim against a tool whose own class scheme *defines* R by receptor architecture.
Location: Title; Abstract; conceded in Results §1 ("The concern is not that the model malfunctions…").
Evidence: PRGminer's Phase II labels NLR, receptor-kinase and RLP architectures as resistance-gene classes (`phase2_kinases.json`); it never claims to separate immune from developmental receptors of the same architecture. The paper acknowledges this in the body, but the title ("flag developmental receptors as plant immune receptors") and abstract frame an on-spec behaviour as a failure of immune discrimination (pattern #34, overclaiming).
Why it matters: as the tool's developer I would argue the headline tests PRGminer against a task it never claimed to solve. The in-text concession should be reflected in the title/abstract so the claim is about *user interpretation*, not model error.
Exact control: none; revise title/abstract to "label receptor architecture as R" rather than imply malfunction. needs_experiment: n.

### R07-8 (MODERATE) The external generalisation claim rests on 23 proteins, contains no developmental receptors, and so cannot speak to the paper's central question.
Location: Methods "external set"; Results §"Generalisation to distant R genes"; Table 6.
Evidence: n=23 (<40% id); "ESM2-35M recovered most (96%)" = 22/23 (CI 0.79–0.99); the set is all R genes, no developmental receptors (Methods), so it tests architecture detection only and "says nothing about immune-versus-developmental discrimination" (the authors' own words). Patterns #23 (underpowered) and #24 (external benchmark).
Why it matters: the Abstract's "architecture-sensitive embeddings recovered most (96%)" reads as a positive generalisation result; on 23 proteins with wide intervals and no negatives it is weak, and it cannot support the dissociation claim as strongly as stated.
Exact control: none feasible (external is locked, single-access); temper the language and foreground the n=23 interval. needs_experiment: n.

---

## MINOR

- **R07-9 (MINOR)** Permutation-null asymmetry: the observed E3 AUROC uses nested tuning (best of 4 configs) while the null uses only the first grid config (`e3v2.py` `cv_scores(..., tune=False)`). For learned methods this biases the observed above the null; BLAST (untuned) is unaffected. It is conservative for the paper's negative conclusion but should be disclosed, as it inflates any nominal learned-method significance (e.g. ESM2-35M p=0.04). needs_experiment: n.
- **R07-10 (MINOR)** A9/E6 is not time-separated from its run (plan and code committed 3 minutes apart on a parallel branch, per the amendment and `e6.py` header "renumbered on merge"). The paper discloses this and labels E6 confirmatory, which is appropriate — but combined with R07-5 (failed-then-softened criterion) E6 should carry no inferential weight beyond "the released call is composition-dominated," which the aa-shuffle alone shows. needs_experiment: n.
- **R07-11 (MINOR)** ESM2 pretraining overlap: the embeddings were pretrained on UniRef including most benchmark proteins (acknowledged, limitation 4). For the E3 retrain-on-contrast this is a mild leakage route for the PLM that is not quantified. needs_experiment: n.
- **R07-12 (MINOR)** "evaluated once, by a single logged access" (Methods) vs two entries in `results/test_access_log.csv` (2026-11-30 03:58 touching a PRGdb external set + Arabidopsis proteome, and 2026-11-30 11:32 the v2 external). The v1 access is disclosed as abandoned history, but "once" is imprecise given two logged external/proteome accesses. needs_experiment: n.

---

## Real-reviewer-pattern checklist (REVIEW/real_reviewer_patterns.md)
- #6 negatives not truly negative → **R07-1 (MAJOR)**; #8 class balance → handled (prevalence ceiling given).
- #5/#7 label provenance, taxonomic bias → acknowledged (limitations 1,7); Arabidopsis-dominated E3 noted by authors.
- #10/#13/#14 leakage/pretraining → well controlled (cluster-disjoint); #13 pretraining → R07-11.
- #15 simple baselines → present (BLAST, Pfam rule, length) — a strength.
- #16/#17/#18 unequal/mis-tuned competitors → **R07-4 (MODERATE)**; #17 also the SVM budget.
- #19 ablations → E6 attempts this but see **R07-5/6**.
- #12 hyperparameter/model selection → nested tuning (good) but null asymmetry **R07-9**.
- #20/#23 statistics/small sets → **R07-2, R07-3, R07-8** (power); bootstrap/permutation present elsewhere.
- #24/#26/#27 external/OOD/deployment → external present but tiny **R07-8**; proteome deployment present (strength).
- #29 circularity → BLAST "passing" the within-family test is partly validating homology against homology; authors are aware but it should be stated as a caveat on E3.
- #34 overclaiming → **R07-7 (MODERATE)**; #35 clarity → the dual positive/negative narrative is hard to follow but defensible.

## Why not more MAJOR/MODERATE
I report 3 MAJOR + 5 MODERATE. The repository is genuinely rigorous: the leakage control, simple baselines, pre-registration, nested tuning, permutation nulls and honest dominant-cluster refit remove most of the standard attack surface. The remaining weaknesses are concentrated where the paper reaches past its definitional findings into inferential ("learned adds nothing," E3 signal) and mechanistic (E6) claims that are under-powered or mis-specified — which is exactly where a competing developer would push. I did not manufacture additional issues because the core shortcut result is, in my judgement, correct and well supported.

## Scores (1–10)
- Novelty: 4 — the robust findings largely restate PRGminer's documented design and the known architecture/length shortcut; the one novel inferential result (E3) is fragile and under-powered; E6 is a nice idea but mis-specified (R07-5).
- Rigour: 7 — strong design and disclosure; dragged down by the unfair SVM budget, the missing larger-PLM control, and the E6 encoding mismatch.
- Statistics: 7 — permutation nulls, Holm, bootstraps and MDE reported honestly; null-tuning asymmetry and the post-hoc A7 criterion are blemishes.
- Reproducibility: 9 — single-command reproduction, logged access, committed results, machine-inserted numbers; exemplary.
- Clarity: 5 — the simultaneous "architecture generalises / homology doesn't / learned adds nothing / homology separates within a family" narrative is dense and the title overclaims.
- Journal fit: 7 — appropriate for Frontiers in Plant Science as a benchmark/negative-result paper if the overclaim and the two missing controls are addressed.

Recommendation: **Major revision.**
