# DECISIONS

## 2026-11-29 D.5 Journal selection
- Chosen: Frontiers in Plant Science, section Plant Breeding. Weighted score 4.25 (next: Microbiology 3.45; Forests & Global Change 3.25; Big Data 3.25).
- Why: only Q1 Frontiers journal with measured median submission->acceptance <= 50 d (50 d, n=60; Plant Breeding 54 d, n=50), JIF 5.9, and the Plant Breeding section routinely publishes genomic-prediction papers on public data (computational fit).
- Alternatives rejected: Front. AI (Q1, JIF 6.7, but median 81 d), Digital Health (75.5 d), Bioinformatics (71.5 d), Big Data (70 d, borderline, low similarity), Microbiology (58 d, low computational fit), Forests & Global Change (54 d, fit 3). Q2/Q3 journals (Genetics, Neuroscience, Robotics & AI, Computer Science, Oncology, Psychiatry, Neurorobotics, Cardiovascular Medicine, Environmental Science, Ecology & Evolution, Sustainable Food Systems, Molecular Biosciences, Neurology) fail hard filter 1.
- Sibling separation: siblings (f_1..f_3) have not chosen journals yet; same journal would be allowed anyway.

## 2026-11-29 E.2/E.3 Topic selection
- Chosen: C1 — distribution-free prediction intervals and FDR-controlled line selection for genomic prediction under realistic breeding shifts (new families, new years/environments, distant populations), with a relatedness-aware calibration scheme.
- Alternatives: 15 others in literature/candidates.md; C14, C2, C5, C12, C15 failed the kill test (subsumed, incremental, or too close to 2025-2026 work).
- Siblings: none had chosen a topic (STATE/siblings.md); C1 is outside the default ML/medical domains. Recheck before topic-frozen.

## 2026-11-29 Topic C1 withdrawn (sibling overlap)
- Evidence: STATE/siblings.md (recheck 2). Decision rule E.2b.5: higher N changes direction. Journal stays Frontiers in Plant Science (allowed to share a journal).
- Return to E.2 with new candidate list excluding conformal-GP topics and sibling primary datasets.

## 2026-11-29 Topic round 2 -> R1 (R-protein predictor re-evaluation)
- Alternatives: R2 phenomic calibration transfer (failed: only 2 open spectral datasets), R8 gas-exchange PIML (prior art + access risk); 12 others scored lower (literature/candidates.md).
- Journal unchanged (Front. Plant Sci.); likely section Plant Bioinformatics or Plant Pathogen Interactions (to be decided with E.6 reference set).

## 2026-11-30 Post-hoc decomposition of E2 N_dev AUROC (exploratory)
- Observation: P-vs-N_dev AUROC 0.84-0.94 for several models, but restricted to architecture-matched positives every model is <=0.51. Decision: report both; treat the matched analysis as exploratory (added to PREREGISTRATION deviations before any release run).

## 2026-11-30 Title (H.2, provisional)
- Top 5: #1, #6, #11, #21, #23 (manuscript/title_candidates.md). Choice: #1, pending release results.

## 2026-11-30 Title revised (after review batch 1)
- v1 title "Plant resistance-protein predictors recognise receptor architecture, not immune function" overstated (reviewers R00/R01/R03/R04): the "not immune function" claim is undecided, not shown.
- New title: "Resistance-protein predictors flag developmental receptor kinases as plant immune receptors" — states the robust, surprising finding (developmental receptors called R) without the unsupported negative. Running title: "R-protein predictors and receptor architecture".

## 2026-12-01 — Response to R11-1 (FATAL): label expansion infeasible; add E5 consequence analysis (amendment A7)
- Checked: experimental GO (ECO:0000269 descendants, no NOT, no IEP), Viridiplantae, for reproduction, abiotic response, hormone response/signalling, symbiosis (nodulation, AM, symbiotic bacterium/fungus). Swiss-Prot receptors without any defence annotation gained: abiotic 6, hormone 3, hormone signalling 3 (overlapping), reproduction 0 new (all 39 already N_dev), symbiosis 0. Unreviewed UniProtKB entries with any of the experimental annotations (incl. defence/development): 549, of which receptor-architecture by Pfam xref: 16 NLR, 3 LRR-RLK, 3 LRR-RLP, 1 lectin-RLK. Net gain to the matched LRR set < 10 proteins and ~0 new 30%-identity clusters.
- Alternatives considered: (a) homology-propagated labels (rejected: circular for a homology test); (b) IEA-inclusive labels (rejected: R01 label-quality criticism); (c) reposition as Methods article (kept as fallback); (d) quantify the practical consequence across crop proteomes (chosen: E5) + honest 12-test E3 family with cluster-robustness criterion.

## 2026-12-02 — Specialty section: Plant Bioinformatics (V2-15, R00-14)
- Decision: submit to Frontiers in Plant Science, section Plant Bioinformatics (not Plant Breeding).
- Alternatives: Plant Breeding (original choice for the abandoned genomic-selection topic); Plant Pathogen Interactions.
- Reason: the study evaluates computational predictors and benchmarking practice; the 16-article reference set is dominated by Plant Bioinformatics papers (supplementary/tableS1_fps_reference_set.csv) and PRGminer itself appeared there. Plant Pathogen Interactions is the fallback if the editor judges the immune-receptor biology central.

## 2026-12-02 — Secondary pre-registered analyses computed (V2-16)
- A1 item 8 promised secondary metrics; computed in scripts/secondary_v2.py (threshold metrics, Brier/ECE, Newcombe, 40/60/90% identity sensitivity for fast methods, implied precision upper bound). Not computed: paired method comparisons beyond those already reported with Holm (Supplementary Table S5 covers bootstrap differences). Alternatives: declare as deviation without computing; rejected because they were cheap.

## 2026-12-02 Title narrowed (R02-1, R02-5; session 5)
- Old: "Resistance-protein predictors flag developmental receptor kinases as plant immune receptors".
- New: "The PRGminer resistance-protein predictor and retrained sequence classifiers flag developmental receptors as plant immune receptors" (16 words; R13-5: the developmental set includes RLPs).
- Alternatives considered: "Released and retrained R-protein predictors label developmental receptor kinases as immune receptors" (vaguer about which tool); keeping the old title (rejected: generalises from one released tool; DREM, R-Predictor, PlantDRPpred not evaluated).
- Reason: the only released tool run is PRGminer; the claim is limited to it and to re-implementations. Conclusion sentence narrowed the same way.

## 2026-12-02T10:54Z (session 6) — merge of two parallel session-2 lines; E6 renumbering
- Discovered two independent session-2 lines that both branched from base 631ac7c and never merged: `claude/kind-euler-owjek1` (main; 5 sessions, verifier cycles 2+3, reviews through R13, E5 crop proteomes, S-A8) and `claude/intelligent-euler-lvfov7` (2 sessions; redid E3 A6, wrote responses R05/R11/R12, added a perturbation-attribution experiment of the released PRGminer labelled "E5"/"A7" on that branch).
- Decision: base the merged line on **kind-euler** (most completed review work and the most conservative manuscript). The two lines' E3 A6 results.json (blast_nn, esm8m_lr, esm35m_lr) are numerically identical — an independent reproduction, recorded as such.
- intelligent-euler's "E5"/"A7" collides with the main line's existing A7 (crop-proteome E5) and E5 outputs. Renumbered its experiment to **E6 / Amendment A9** to avoid overwriting a pre-registered amendment and a committed result. Its code → src/rprot/e6.py (output path results/runs_v2/E6/); its predictions/meta copied verbatim.
- E6 status: reported as a **secondary, exploratory-confirmatory** analysis, not a primary endpoint, because its plan (e2bf651) and implementation (8eedd99) were committed 3 minutes apart on the same branch, so the pre-registration is not independently time-separated from the run. The A9 record states this. Holm family: the plan names 4 tests but lists comparisons defining only 2 (0th-order shuffle ΔP; defining-domain vs control deletion ΔP); Holm applied over those 2.
- Rejected: intelligent-euler's reframing of E3 to "homology robustly separates immune from developmental receptors, learned features add nothing beyond it" (commit 30e99ca). The main line already contains the underlying fold-count fix (885ec6d) and, after more review cycles, reports the drop-dominant AUROC with the dominant-cluster caveat and low-power hedge. Kept the main line's wording; archived the alternative under archive/intelligent-euler/ for provenance.

## 2026-12-03 session 15: retitle (R11-1 FATAL, verifier cycle 4b)
- New title: "Plant resistance-protein predictors detect receptor architecture, not immune function: a homology-controlled benchmark with developmental receptor decoys".
- Alternatives: keep PRGminer-centred title (rejected: verifier says it frames a discovery about one tool; R11-1/R14-3 ask to centre the benchmark contribution).
- R00-4: PRGminer repo (commit 15322bf) ships only an unlabelled 298-seq example, so the published independent test split cannot be rerun; stated in Results.
- R02-1: DREM/R-Predictor not evaluated (post-hoc to pre-registration); stated in Methods. Optional upgrade: evaluate them in a new amendment.

## 2026-12-03 (session 16) — author details and availability (USER INSTRUCTION)
- Authors: P N Bhargav Teja (first author); second author = placeholder (AUTHOR_2), corresponding author; both Vellore Institute of Technology (VIT), Vellore, Tamil Nadu, India. Corresponding e-mail still a placeholder.
- Funding: none ("no financial support received"). Competing interests: none.
- Code availability: "made available by the corresponding author on request" (replaces public repository + Zenodo DOI). All "in the (code) repository" pointers in the manuscript changed accordingly; cover letter and CITATION.cff updated.
- Note for authors: Frontiers' data policy expects data/code in a public repository where possible; "on request" may be queried at technical check. Source data remain public (listed in the statement).

## 2026-12-03 (session 16) — retitle 2 (R08-8 / R11-1 verifier cycle 4c)
- New title: "Plant resistance-protein predictors track receptor architecture: a homology-controlled benchmark with developmental receptor decoys".
- Why: the session-15 title asserted a negative ("not immune function") that the within-architecture test cannot establish (absence of evidence) and generalised beyond the tools tested. Kept its benchmark-centred framing (R11-1/R14-3).
- Alternatives: keep session-15 title (rejected, R08-8); PRGminer-only title (rejected earlier by verifier 4b).

## 2026-12-03 (session 17) — novelty iteration 3: E7 function-transfer horizon (amendment A12)
- User directed: stop reviews, improve novelty with new experiments, get strong results first, then write.
- Chose a POSITIVE, quantitative experiment that extends the paper's negative thesis: measure how far immune-vs-developmental function transfers as sequence identity falls, and whether ESM2 (to 650M) beats homology. Pre-registered A12 before running; addendum (domain-resolved embeddings, strict identity) added before that sub-analysis.
- Result: transfer horizon ~40-50% identity for ALL methods (architecture-stratified AUROC, 2000x cluster bootstrap). ESM2-650M whole-sequence transfers one identity step further than BLAST (40% vs 50%) ONLY under the strict ('anycov') identity definition; domain-resolved embeddings did not help. Honest, modest positive + a clean quantitative limit. Alternative considered (train a new bigger-labelled-set predictor to claim a win) rejected: not supported by data and would be the very overclaim the paper criticises.

## 2026-12-04 (session 17 cont.) — three more novelty experiments (A13/A14/A15), different kinds
- User: do more experiments, different kinds, to secure reviewer interest.
- E8 (A13) representational geometry: ESM2 embeddings organise receptors ~6x more by architecture than by immune function (ESM2-650M distance-R2 0.49 vs 0.08; kNN purity 0.88 vs 0.77). Fig 10 (t-SNE + R2 bars).
- E9 (A14) positive-control transfer: same E7 framework detects kinase presence to 20% id, LRR to 30%, RD/non-RD catalytic motif to 40% -> the flat immune-function horizon (E7) is biology, not low power.
- E10 (A15) calibration: PRGminer gives 99% of developmental receptors p>0.9 (mean 0.985); ESM2 ~85%; composition RF least overconfident (0.34). The best architecture detectors are the most confidently wrong. Fig 11.
- All three reinforce the central dissociation (architecture vs function) from new, independent angles (geometry, power control, reliability). Honest; no overclaim.
