# Review R06 — Compute, deployment, scaling, cost–benefit

Reviewer R06 (independent, cycle 3). Focus: latency, memory, energy, scaling; whether any
learned gain justifies its cost; whether a lightweight baseline is nearly as good; whether the
practical recommendation is backed by a cost comparison. Plus amendment A9 / experiment E6
(perturbation attribution), and every item of REVIEW/real_reviewer_patterns.md.

Default stance per brief: reject unless the paper proves otherwise. The science here is largely
sound and the hardware is adequate; my issues are about reporting-integrity and cost evidence
that was pre-registered and measured but dropped, and about how hard E6 is leaned on.

## Summary verdict

The central scientific conclusion — that no learned method adds measurable discrimination beyond
a *free, untrained* domain rule and a seconds-cheap BLAST baseline — is itself the strongest
possible cost–benefit statement, and it is supported by the AUROC comparisons (Table 3, Table 4).
A reader does not need latency numbers to conclude that a 500-tree random forest, a quadratic-time
RBF-SVM and ESM2 embeddings are not worth their cost when they lose to a zero-cost rule. That is a
genuine strength and I credit it.

But two pre-registered secondary outcomes that exist precisely to quantify the cost side of this
argument — "inference time per 1,000 proteins" and "parameters" (PREREGISTRATION.md line 45) — are
computed by the code and then reported nowhere in the manuscript, tables or supplement. The paper's
practical recommendation ("read predictions as receptor inventories; use domain-annotation tools
such as NLRtracker/NLR-Annotator; prioritisation needs other evidence") is a *deployment* recommendation
and is argued only on transparency grounds, with no latency/memory/model-size comparison between the
tools it recommends and the tools it dispenses with. This maps directly onto real-reviewer pattern #33
(runtime/memory scaling vs competitors, 6/30 reports). Fixing it is cheap because the numbers are
already in the committed results.

E6 (A9) is honestly flagged as not time-separated from its run (3-minute commit gap) and as
confirmatory, but the Abstract and Results lean on it harder than that disclosure warrants
("confirmed the mechanism directly", "a causal counterpart"), and its one *strict* pre-registered
prediction (exact invariance to the dipeptide-preserving shuffle) failed its own stated failure
criterion yet the claim was softened rather than withdrawn.

Recommendation: **Major revision**.

## Verified facts (from the repository, read-only)

Hardware/environment: every env.json under results/runs_v2 records `{"n_cpu": 4}` (and python 3.13.18);
`nproc`=4, 15 GB RAM, no GPU, consistent with the Methods statement. I confirmed the claims are
compute-feasible on that hardware:

- Released PRGminer is a TFLite model: phase1 50.75 MB, phase2 25.95 MB on disk. Re-running the
  released scorer on the maize proteome (39,312 proteins, 14.5M residues) on 4 CPU: model load 2.3 s,
  DPC featurisation 14.0 s, Phase-I inference 34.9 s, Phase-II 14.3 s; **peak RSS ~766 MB**. So the
  predictor itself is cheap: sub-millisecond per protein, <1 GB RAM. 4 CPU / no GPU is *sufficient*
  for every claim the paper makes about running PRGminer on a proteome. This is a point in the paper's
  favour, and it is not stated.
- E5 `summary.json` records only `prgminer_seconds` per species (arabidopsis 169.2 s, maize 265.9,
  potato 420.4, rice 324.6, soybean 447.1, tomato 409.0; 6.2–11.9 s per 1,000 proteins). The far
  larger cost of the E5 pipeline is the all-vs-labelled BLASTp nearest-homolog step, which I timed at
  **2 min 46 s for maize alone** on 4 CPU — i.e. the "nearest characterised homolog" analysis, not the
  predictor, dominates E5 wall time. None of this is reported.
- Retrained-method costs are in every metrics.json `seconds` field (summed over 10 seeds): RF AAC/DPC
  ~3,081 s (cluster30) + 3,030 s (random); SVM-CKSAAP ~645 s + 662 s; ESM2-8M ~581 s + 362 s;
  ESM2-35M ~406 s + 398 s; BLAST ~15 s; Pfam rule ~8 s; length ~11 s. The untrained domain rule and
  BLAST are two to three orders of magnitude cheaper than the random forest and the SVM. **These
  numbers make the cost–benefit case concretely and are omitted.**
- E1 release meta.json literally stores inference time per 1,000 proteins (1.49 ms/1k locked, 1.87
  ms/1k PRGdb, 0.76 ms/1k Arabidopsis). The pre-registered "inference time per 1,000 proteins"
  secondary outcome therefore *was computed* and then not reported.
- Parameters: tableS4 (sens/spec/mcc/brier/ece) and tableS4_other (identity-sensitivity) contain no
  parameter counts; the only parameter figure anywhere is the DPC-CNN's 50.6M in a deviation note for
  a model that was dropped. ESM2 8M/35M appear only in method names; RF/SVM/BLAST have no size. The
  pre-registered "parameters" secondary outcome is not reported for the methods actually evaluated.

E6 verification (statistics_v2.json E6, predictions.csv.gz, src/rprot/e6.py):

- Call-rate collapse under single-residue shuffle (0.993→0.506) and near-invariance under the
  dipeptide shuffle (0.993→0.993) and domain deletion (0.993→0.915) reproduce as reported. The
  mechanism claim (composition, not architecture) is directionally well-supported.
- **The strict pre-registered prediction failed its own criterion.** PREREGISTRATION A9 states:
  "if the composition-preserving shuffle changes any released probability by more than 0.01, the
  invariance claim is withdrawn." The committed result: `dpc_frac_within_0p01` = 0.987, i.e. **1.3%
  (7 of 540) exceeded 0.01**, `dpc_dP_absmax` = 0.086, only 434/540 exactly zero. By the letter of
  the pre-registered rule the invariance claim is withdrawn; the manuscript instead keeps a softened
  "near-invariance" claim and says the strict prediction "was withdrawn in favour of near-invariance
  under its own pre-set failure criterion" — but the pre-set criterion was a *withdrawal* trigger, not
  a near-invariance threshold, so this is circular.
- **Why the "DPC-preserving" shuffle is not actually DPC-preserving for the model.** PRGminer's DPC
  (external/PRGminer/PRGminer/utils.py) uses Python `seq.count(dp)`, which is *non-overlapping*
  (`"AAA".count("AA")` = 1). The Eulerian trail preserves the true adjacent-dipeptide *multiset*, but
  non-overlapping counts of repeated dipeptides are arrangement-dependent, so the features the model
  reads are *not* identical. I measured max per-feature DPC differences of 0.38–0.66 for individual
  proteins (e.g. RefPlantNLR|Pb1, Q94C77). This is the mechanistic reason the strict ΔP=0 prediction
  was always going to fail, and it should be stated rather than glossed as "near-invariance".
- Domain-deletion control is weaker than the text implies. The length-matched non-domain control
  could not be constructed for **126 of 540 proteins** (meta.json `ctrl_fail`: 68 N_dev, 54 P_imm_exp,
  4 RefPlantNLR), because for those the deleted domains are ≥~59% of the sequence (median delfrac of
  the failures 0.59) and there is no equally long contiguous non-domain run. So the paired
  deldom-vs-control Wilcoxon (p 1.3e-14) runs on 414 proteins that are overwhelmingly RefPlantNLR
  NLRs (403/414); for N_dev — the class whose mislabelling is the paper's whole point — only **1**
  protein enters the paired control test. The "deletion barely changes the output" conclusion is thus
  essentially an NLR-only result; for developmental receptors the domain-deletion arm is nearly
  uncontrolled. The text does not surface this imbalance.

## Issues

### R06-1 (MAJOR) — Pre-registered secondary outcomes (inference time, parameter counts) computed but omitted
Location: Methods "Metrics and statistics" / PREREGISTRATION.md line 45; absent from Tables, Supplement.
Evidence: Pre-registration lists "inference time per 1,000 proteins, parameters" as secondary
outcomes. The code computes them (E1 meta.json stores ms/1k = 1.49/1.87/0.76; every E2/E3 metrics.json
stores `seconds`; E5 stores prgminer_seconds). None appear in the manuscript, tableS4 or any figure.
Why it matters: A pre-registered outcome that is measured and then silently dropped is a
reporting-integrity deviation — exactly the kind cycle-3 reviewers are told to catch — and here the
dropped outcome is the quantitative backbone of the paper's cost-based recommendation.
Fix: Add a short secondary table (methods × model size/params × training time × inference time per
1,000 proteins × peak RAM) from the committed results, and one sentence in Methods/Results. Note
explicitly that the untrained domain rule and BLAST are 2–3 orders of magnitude cheaper than RF/SVM
and need no model file, and that the released PRGminer runs a full crop proteome in minutes on 4 CPU
with <1 GB RAM. needs_experiment: n (numbers already exist).

### R06-2 (MODERATE) — Deployment recommendation not backed by any cost/latency/memory comparison
Location: Discussion ("For users … read as an inventory … annotation tools … produce more
transparently"); Abstract ("receptor inventories").
Evidence: The recommendation to prefer domain-annotation tools and to treat predictions as
inventories is a deployment claim, argued only on transparency/interpretability. No runtime, memory,
model-size or scaling comparison between the recommended tools (NLRtracker/NLR-Annotator), the
released PRGminer and the retrained learned methods is given. Real-reviewer pattern #33
(runtime/memory scaling vs competitors) appears in 6/30 collected reports.
Why it matters: "Use the simpler tool" is far more persuasive when the simpler tool is also shown to
be cheaper; the omission leaves the practical recommendation weaker than the evidence on disk allows.
Fix: Fold the R06-1 cost table into the recommendation: state that the lightweight baselines are not
only as accurate but effectively free and model-free. needs_experiment: n.

### R06-3 (MODERATE) — E6 is not time-separated from its implementation yet is leaned on as direct causal confirmation
Location: Abstract ("Perturbing the released model's inputs confirmed the mechanism directly");
Results "What the released model reads"; Methods "Attribution by input perturbation"; A9.
Evidence: A9 records the plan committed at 08:38 and the run at 08:41 (3 minutes) on a parallel
branch, "very likely written together", "not independently time-separated". The manuscript discloses
this but the Abstract/Results still frame E6 as having "confirmed the mechanism directly" and as "a
causal counterpart", language appropriate to a blind pre-registered test, not a 3-minute-separated
confirmatory one.
Why it matters: Over-claiming the evidential status of a post-hoc-adjacent analysis; reviewers
routinely flag exactly this (patterns #11/#30 family).
Fix: Downgrade the framing to "a confirmatory, not independently pre-registered, perturbation
analysis consistent with the benchmark result" in the Abstract and Results, matching the Methods
caveat. needs_experiment: n.

### R06-4 (MODERATE) — E6 strict pre-registered failure criterion was triggered but the invariance claim was softened, not withdrawn
Location: Methods "Attribution by input perturbation"; Results; statistics_v2.json E6.
Evidence: A9 failure criterion: ">0.01 change ⇒ invariance claim withdrawn." Result: 1.3% (7/540)
exceeded 0.01, max 0.086. The claim is retained as "near-invariance". The underlying cause is that
PRGminer's DPC uses non-overlapping `str.count`, so the Eulerian shuffle does not preserve the model's
actual features (I measured per-feature DPC diffs up to 0.66), meaning exact invariance was never
attainable.
Why it matters: Adhering to a pre-registered failure rule only when it passes undermines the value of
pre-registering it; and the stated rationale is circular.
Fix: State plainly that the strict invariance prediction was *refuted* by its own criterion, explain
the non-overlapping-count reason, and recast the finding as empirical near-invariance (98.7% within
0.01, max 0.086) with no invariance claim. needs_experiment: n.

### R06-5 (MODERATE) — Domain-deletion control missing for 126/540 proteins; developmental receptors effectively uncontrolled
Location: Results "What the released model reads"; Figure 8 / Table 7; E6 meta.json.
Evidence: Length-matched non-domain control unconstructable for 126 proteins (68 N_dev, 54 P_imm_exp,
4 RefPlantNLR); the paired deldom-vs-control test runs on 414 proteins, 403 of them RefPlantNLR NLRs
and only 1 N_dev. The "domain deletion barely changes the call" conclusion is thus an NLR-dominated
result, while the developmental-receptor case — the paper's thesis — is nearly uncontrolled in this arm.
Why it matters: The causal claim is weakest exactly where the paper needs it most.
Fix: Report the per-class breakdown of control availability and the deldom effect, and qualify the
domain-invariance conclusion to the NLR subset where the control exists. needs_experiment: n.

### R06-6 (MODERATE) — Proteome-scale cost of the embedding methods is never measured, though they are the methods claimed to generalise
Location: Results "Generalisation to distant R genes"; Discussion.
Evidence: ESM2 embeddings are computed only for the ~900 benchmark sequences (data/interim/features
caches). The paper claims ESM2-35M "recovered most" (96%) of distant R genes and that
architecture-sensitive embeddings generalise, implicitly positioning them as the function-relevant
method. No cost of running ESM2 on a full crop proteome (up to 55,836 proteins, CPU-only, with the
>1,022-residue windowing the Methods describe) is reported, so a reader cannot weigh the embeddings'
generalisation against their deployment cost at the scale discovery actually operates.
Why it matters: A scaling/cost claim is implied for the one learned method that performs, but never
quantified; "nearly as good baseline" (domain rule) is asserted against generic negatives but the
counter-case (embeddings at proteome scale) is left costless on paper.
Fix: Either report an estimated/measured ESM2 proteome-scale cost (per-1,000-protein embedding time,
RAM) or explicitly scope the generalisation claim to the 23-protein external set and state that
proteome-scale embedding cost was not evaluated. needs_experiment: y (a single CPU timing run) / n if
scoped in text.

### R06-7 (MINOR) — Total compute budget and energy not reported; "reproduces every result" is many CPU-hours
Location: Methods "Software and hardware".
Evidence: Summed metrics.json `seconds` put the retrained-method runs alone near ~2.5 CPU-hours
(RF ~1.7 h), plus E5 BLAST (~2.8 min/species × 6) and permutation nulls; the text advertises only
"a quick mode … in minutes". No total wall-time, CPU-hour or energy figure is given, though the
journal and reproducibility reviewers increasingly ask for it.
Why it matters: Reproducibility planning and the paper's own cost framing both benefit from a stated
budget.
Fix: Add one sentence with the approximate full-run CPU-hours and peak RAM. needs_experiment: n.

### R06-8 (MINOR) — Unequal training budget for the SVM weakens like-for-like cost/performance comparison
Location: Methods "Predictors" (A5); real-reviewer pattern #17.
Evidence: The RBF-SVM trains on all positives + a fixed 2,000-negative subsample (quadratic scaling),
while every other method uses all generic negatives. Disclosed, but it means the SVM's low AUROC and
its cost are both measured under a different data budget than its competitors.
Why it matters: Pattern #17 (unequal tuning/parameter/data budgets) appears in 7/30 reports; the
asymmetry should not be read as a pure algorithmic verdict on CKSAAP-SVM.
Fix: Note in the relevant result that the SVM's negative set differs, so its comparison is
budget-limited, not purely methodological. needs_experiment: n.

## real_reviewer_patterns.md coverage (compute-relevant items)

- #33 (runtime/memory scaling vs competitors): **not addressed** — see R06-1, R06-2, R06-6. Primary gap.
- #17 (not like-for-like; unequal budgets): partially — SVM negative subsample (R06-8), disclosed.
- #12/#32 (hyperparameter/selection detail, under-specified thresholds): adequately handled — nested
  tuning, grids in tableS3, thresholds stated; no compute-side issue.
- #11/#30 (pre-registration adherence / post-hoc framing): E6 (R06-3, R06-4) is the compute-adjacent
  instance.
Other patterns (negative-set design, homology leakage, label quality) are within other reviewers'
remits and are, from a compute standpoint, handled competently.

## Why not more than the above
I looked specifically for compute/deployment defects and found the reporting gaps above. I did not
manufacture latency "problems": the hardware is in fact sufficient, the predictor is genuinely cheap,
and the core cost–benefit conclusion (free rule ≥ learned models) is correct and well-evidenced. The
issues are that the quantitative cost evidence was pre-registered, computed and then dropped, and that
E6 is pushed slightly past what its design supports. These are fixable from material already in the
repository.

## Scores (1–10)

- Novelty: 5 — the re-evaluation framing is valuable but, as prior reviewers noted, several robust
  findings restate PRGminer's documented design; E6 adds a causal angle but is confirmatory.
- Rigour: 6 — strong protocol; weakened on the compute side by dropped pre-registered outcomes and the
  NLR-dominated E6 control.
- Statistics: 7 — careful nulls, Holm families, cluster bootstrap; E6 failure-criterion handling (R06-4)
  is the blemish.
- Reproducibility: 7 — single-command reproduction, logged accesses, checksums, pinned versions; loses
  points for not reporting the compute budget/outcomes it measured (R06-1, R06-7).
- Clarity: 7 — generally clear; cost/deployment claims under-supported relative to their prominence.
- Journal fit: 7 — appropriate for Frontiers in Plant Science as a benchmark/re-evaluation.

## Recommendation: Major revision
