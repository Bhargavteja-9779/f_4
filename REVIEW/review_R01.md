# Review R01, round 1. Plant immunity domain expert (NLRs, PRRs, receptor-kinase biology)

Manuscript: "Plant resistance-protein predictors recognise receptor architecture, not immune function"
Target: Frontiers in Plant Science, Original Research
Reviewer focus: whether the domain claims are correct, the provenance of the immune and developmental labels, contamination by dual-function receptors, NLR vs RLK conflation, and significance for plant-immunity readers.

## Summary of the submission

The authors assemble immune positives (RefPlantNLR plus Swiss-Prot receptors with experimental GO:0098542 annotations) and three negative tiers (generic, length-matched generic, and "developmental receptors" with experimental GO:0032502 and no defence annotation). They run the released PRGminer, retrain several published-style predictors plus ESM2, BLAST and a Pfam rule, and conclude that current predictors recognise receptor architecture and length, not immune function. The central domain claim rests on two analyses: the exploratory comparison of non-NLR immune receptors with developmental receptors (Figure 3D), and E3, in which 28 immune and 57 developmental non-NLR receptors in 15 clusters are trained on directly (Figure 5, Table 4).

The question is worth asking. Shortcut learning in R-protein predictors is a real problem for FPS readers, who use these tools for crop R-gene discovery. The PRGminer result (67/68 developmental receptors called R) is a clear, reproducible and useful observation. My concerns are about the biology of the labels that support the stronger claim, "no method identifies immune function". I inspected `data/processed/rprot_proteins.tsv`, the raw QuickGO downloads in `data/raw/uniprot/` and `src/rprot/build_sets.py`, and looked up every P_imm_exp and N_dev accession in UniProt. The non-NLR immune class, which carries the headline conclusion, contains clear mislabels, positives admitted by a code bug, and many dual-function receptors. Meanwhile dozens of canonical immune receptors, including XA21, which the Introduction uses as an example, are left out of the positives altogether. The architecture-matched contrast is also not matched at the subclass level, and the cluster-disjoint design makes a null result for E3 close to inevitable. In its current form, the evidence does not support the conclusion as worded.

## Verified label problems (accessions)

These come from `rprot_proteins.tsv` (label, arch), the QuickGO rows in `data/raw/uniprot/quickgo_GO_0098542_exp.tsv` and `quickgo_GO_0032502_exp.tsv`, and the UniProt entry names.

**A. Positives (P_imm_exp) that are not immune receptors, or were admitted by error**

| Accession | Protein | Problem |
|---|---|---|
| Q9ZU46 | ZAR1_ARATH, *ZYGOTIC ARREST 1*, an LRR-RLK (At2g01210) | **Gene-symbol collision.** Its only immune annotation is GO:0062207 (EXP, PHI-base, PMID:28288096). That PMID is the ZAR1 **NLR** paper (Seto et al. 2017), and TAIR attaches the same PMID to the real NLR ZAR1, Q38834 (RPP13L4, At3g50950). The NLR ZAR1 itself is in U_receptor_unlabelled. A zygote-division RLK is a positive and the canonical resistosome NLR is excluded. |
| Q9SSD1 | TMM, TOO MANY MOUTHS (RLP17) | Stomatal-patterning LRR-RLP and an ERECTA-family partner; the textbook developmental RLP. Admitted on one IMP annotation to "regulation of antifungal innate immune response" (GO:1905034), and it also carries experimental developmental annotations. It should be in N_dev or excluded, not a positive. |
| Q9SN38 | RLP51 / SNC2 / PDO1 | Its only row in the GO:0098542 file is **NOT**\|involved_in (GO:0009682). `build_sets.py` ignores the QUALIFIER column. Biologically SNC2 does have an immune role, so the label is right by accident, but the pipeline is wrong. |
| Q9FT77 | RLM3 | Same bug: its only annotation is NOT-qualified. |
| Q9C5Q9 | PP2-A5, a phloem-protein-2-like protein with a TIR domain | Only IEP evidence (expression pattern) to a JA/ET systemic-resistance term. It is not an immune receptor, and IEP is not functional evidence. |
| Q9LW83 | CES101 (G-type lectin RLK) | One IMP to "innate immune response". Weakly supported; please justify it or move it to a "putative" class. |

**B. Dual-function proteins routed into the positives** (in both the immune and the developmental experimental-GO files; `build_sets.py` checks immune evidence first and never checks developmental evidence for positives)

F4I2N7 (RLK7), O48849 (RLP23), Q7XV05 (OsSERK2), Q9LFS4 (CIK5/NIK1), Q9M021 (LecRK-VI.2), Q9SKB2 (SOBIR1/EVR, abscission), Q9SKG5 (SERK4/BKK1), Q9SSD1 (TMM) and Q9ZU46 (ZAR1-RLK). These are 9 of the 34 non-NLR positives. Further positives are best described as co-receptors, growth receptors or regulators rather than immune receptors: Q94F62 (BAK1, the BRI1 co-receptor), Q9ZVR7 (PSKR1, the phytosulfokine growth receptor) and Q9ASS4 (BIR1, a negative regulator of cell death). Taking A and B together, roughly 15 of the 34 non-NLR "immune receptors" are mislabelled, rest on weak evidence or are dual-function.

**C. Paralogue pairs split across the two classes by annotation depth, not by biology**

- SERK family: SERK1 (Q94AG2) and SERK2 (Q9XIC7) are in N_dev; BAK1/SERK3 (Q94F62), SERK4 (Q9SKG5) and OsSERK2 (Q7XV05) are positives. All are shared co-receptors for both developmental and immune LRR-RLKs.
- CIK family: CIK2 (Q0WVM4), CIK3 (Q8VYT3) and CIK4 (C0LGU5) are in N_dev; CIK5/NIK1 (Q9LFS4) is a positive.
- MIK1/PXL2 (Q9M0G7) is in N_dev, while MIK2 (Q8VZG8), the SCOOP phytocytokine immune receptor, is left out (U).
- RLP2 (Q9SHI3) is in N_dev and the tandem neighbour RLP3/RFO2 (Q9SHI4) is a positive.
- ERECTA itself (Q42371) is excluded because it has defence annotations, but ERL1 (C0LGW6) and ERL2 (Q6XAT2) are N_dev. The ERECTA family is reported to act jointly in ERECTA-dependent immunity (e.g. Jordá et al. 2016, Front Plant Sci), so the authors should check the literature on ERL1/ERL2.
- WAK1 (Q39191) is U (defence), while WAK2 (Q9LMP1) and WAK4 (Q9LMN6) are N_dev. WAK2 is needed for responses to pectin and oligogalacturonides, and WAKs are a major class of cloned R genes in cereals (Stb6, Htn1, Xa4, ZmWAK).

**D. Canonical immune receptors missing from the positives.** The GO:0098542 descendant query omits most annotations to "defense response to bacterium/fungus" as served by QuickGO. 76 receptor-architecture proteins with experimental, non-NOT annotations to GO:0006952 (a file the authors downloaded but never used) are parked in U_receptor_unlabelled. They include XA21 (Q1MX30), Cf-9 (Q40235), PEPR2 (Q9FZ59), MIK2 (Q8VZG8), RLP1/ReMAX (Q9LNV9), RLP30 (Q9MA83), RLP21, LecRK-I.9/DORN1 (Q9LSR8), WAK1 (Q39191), IOS1 (Q9C8I6), BIR2 (Q9LSI9), ZAR1-NLR (Q38834), ADR1 (Q9FW44), ADR2, RPS6 (F4KHH8), RPP5 (F4JNB7), SUMM2 (P60838), CSA1, RPP7, LOV1, DSC1/DSC2, RUN1 and RPV1. PEPR1 (Q9SSL9) has no experimental defence GO at all, which shows how incomplete GO is as a source of ground truth.

**E. Architecture-calling errors**

- Q6Q4D0, TONSOKU/MGOUN3, a nuclear LRR–TPR genome-maintenance protein, is called "LRR-RLP" in N_dev. The only domain hit is LRR_6, and the Kyte–Doolittle heuristic produced a false transmembrane call.
- OsCERK1 (A0A0P0XII1) and MtNFP (Q0GXS4) get arch = "none" because divergent plant LysM motifs fall below the Pfam gathering threshold. OsCERK1 is therefore absent from the benchmark.
- RefPlantNLR TN/TX proteins CHS1, TN2 and the full TNL DSC2 are called "TIR-only", and Pb1 (an atypical CNL) is called "none". TN2 then enters the "non-NLR, architecture-matched" positives of the Figure 3D analysis (29 = 28 P_imm_exp + TN2).

## Issues

### R01-1 (FATAL as it stands): the non-NLR immune class that carries the headline claim is contaminated
- **Location:** Methods "Positive sets"; Results "That stability did not reflect immune function" and E3; Figure 3D, Figure 5, Table 4; `src/rprot/build_sets.py` lines ~118–121; `data/processed/rprot_proteins.tsv`.
- **Evidence:** Sections A–C above. ZAR1-RLK (Q9ZU46) and TMM (Q9SSD1) are developmental proteins labelled immune. Two positives exist only because NOT qualifiers are ignored, and one rests on IEP alone. Nine of 34 non-NLR positives also carry experimental developmental annotations. Paralogues of the same co-receptor family sit on both sides of the contrast. Taken together, roughly 40% of the 28–34 proteins are doubtful.
- **Why it matters:** The abstract's strongest claim ("no method was better than chance", "do not identify immune function") rests on 28 immune vs 57 developmental receptors in 15 clusters. Label noise at this level is enough on its own to push AUROC to 0.5. As it stands, the null result cannot be told apart from a labelling artefact.
- **Fix:** Curate the non-NLR immune class by hand with a documented rule: a direct PRR or RLP for a defined MAMP/DAMP/effector, or a cloned R gene with genetic evidence. Give the literature reference for each protein in a supplementary table. Remove or separately label co-receptors, adaptors and regulators (BAK1, SERK4, OsSERK2, SOBIR1, BIR1, NIK1, PSKR1). Move TMM and ZAR1-RLK out, and report the ZAR1 PHI-base mapping error to the curators. Re-run Figure 3D and E3 on the curated set and report the old and new results side by side.
- **Needs experiment:** y (re-run of E2-decomposition and E3; computation only)

### R01-2 (MAJOR): the GO:0098542 query excludes most well-known immune receptors
- **Location:** Methods "Positive sets"; `scripts/get_data_rprot.py` (QG query); `data/DATASETS.md` (369 vs 1,274 proteins).
- **Evidence:** As retrieved, GO:0098542 descendants give 504 annotation rows and 370 proteins. The GO:0006952 download (2,122 rows) was not used. 76 receptor-architecture proteins with experimental, non-NOT GO:0006952 annotations, including XA21, Cf-9, PEPR2, MIK2, RLP1, RLP30, DORN1, WAK1, ZAR1-NLR, ADR1, RPS6 and SUMM2, are U_receptor_unlabelled and never evaluated. The Introduction names Xa21 as an archetypal PRR, but Xa21 is not a positive.
- **Why it matters:** The non-NLR positive class is small (28 in development) partly because of this query. More than doubling it would narrow the 15-cluster intervals that the authors themselves list as the main limitation. It would also stop the positives being a biased sample of whatever happened to be annotated to specific child terms.
- **Fix:** Use GO:0006952 descendants (excluding NOT and IEP) plus a curated list drawn from the literature on PRRs and cloned R genes (Boutrot and Zipfel 2017; Kourelis and van der Hoorn 2018; RefPlantNLR for NLRs). Report how many proteins each source adds, and re-run E2-decomposition and E3.
- **Needs experiment:** y

### R01-3 (MAJOR): dual-function receptors are moved into the positives, not removed, and the manuscript says the opposite
- **Location:** Discussion, limitations paragraph ("we excluded proteins with any defence annotation from the developmental set, which removes such dual-function receptors"); `build_sets.py` label precedence.
- **Evidence:** Excluding defence-annotated proteins from N_dev does not remove them from the study. Because `P_imm_exp` is assigned first, every dual-function receptor with experimental immune evidence becomes a positive (BAK1, SERK4, OsSERK2, PSKR1, RLK7, SOBIR1, NIK1, TMM and others; list in B). Meanwhile, SERK1/2, CIK2–4, ERL1/2 and WAK2 stay negatives (C).
- **Why it matters:** For receptor-kinase biology, this is the main confounder. Co-receptors (SERKs, SOBIR1) and growth/immunity trade-off receptors (PSKR1, FER, BRI1–BAK1) are expected to look like developmental receptors because they *are* developmental receptors as well. Putting them in the positives guarantees overlap.
- **Fix:** Use three classes: immune-only, developmental-only, dual or co-receptor. Exclude dual-function and co-receptor proteins from the binary E3 contrast and report them separately (e.g. where PRGminer and the retrained models rank them). Correct the sentence in the Discussion.
- **Needs experiment:** y

### R01-4 (MAJOR): the "architecture-matched" contrast is not matched, and the cluster-disjoint E3 null is close to guaranteed by design
- **Location:** Results Figure 3D and E3; Methods "Immune versus developmental receptors"; Deviations (v).
- **Evidence:**
  - Subclass composition: non-NLR positives are LRR-RLK 12, LRR-RLP 9, lectin-RLK 6, LysM-RLK 4, TIR-only 2 and other 1. N_dev is LRR-RLK 52, other-ectodomain 9, LRR-RLP 6, lectin 1, LysM 0. TIR-only proteins (RBA1 F4HT77, PP2-A5 Q9C5Q9 and RefPlantNLR TN2) are not RLK/RLP architecture at all.
  - Cluster structure: in the development E3 set, six clusters contain only positives (the lectin cluster O64477, the LysM cluster Q6UD73, RBA1, PP2-A5, RLP51 and TMM) and four contain only negatives (e.g. the CrRLK1L cluster Q9SCZ4 with 6 proteins). Under GroupKFold, a held-out lectin or LysM cluster is predicted by a model that has seen no protein of that ectodomain class.
  - The 30%/50%-coverage clusters are joined through the kinase domain: cluster Q9FIL1, whose representative is a 489-aa kinase-only N_gen protein, holds SERKs, CIKs, FEI1/2, LysM-RLKs LYK4/LYK5 and LecRK-IX.2 together.
- **Why it matters:** Immune function is not a property shared across ectodomain families. FLS2, CERK1 and LORE recognise different ligands with unrelated ectodomains, so no biologist would expect a classifier trained on LRR-RLKs to recognise an immune LysM-RLK from sequence. E3 therefore tests cross-family transfer of "immunity", which is biologically implausible. It does not test whether predictors can rank immune over developmental members *within* a receptor family, which is how homology-guided discovery works. Below-chance values (RF 0.32) are what one expects when single-class clusters are held out.
- **Fix:** (i) Restrict the matched analysis to LRR-RLK and LRR-RLP, or report it stratified by subclass. (ii) Drop TIR-only/TN proteins from the "non-NLR receptor" class, since they belong with NLRs. (iii) Add a within-family evaluation, for example leave-one-protein-out within mixed clusters (Q9LYN8, Q9FIL1, Q6JN46, Q8LKZ1) with identity-to-nearest-training-protein bins. (iv) Cluster on the ectodomain only, or report results at 40/60% identity, so that kinase-domain homology does not decide the grouping. (v) Rewrite the interpretation of E3 accordingly.
- **Needs experiment:** y

### R01-5 (MAJOR): the conclusion about immune function is generalised to NLRs, which the design never tests
- **Location:** Title, Abstract, Discussion paragraph 1, Conclusion.
- **Evidence:** NLRs make up about 91% of positives (365 of 401 after de-duplication: 345 RefPlantNLR plus 20 P_imm_exp NLRs; Table 1). There is no developmental-NLR negative class, and functionally non-immune NLRs are rare. For NLRs, architecture is a strong prior for immune function: almost all characterised NLRs act in immunity, including the helpers ADR1, NRG1 and NRC and the autoimmunity/hybrid-necrosis NLRs. The paper shows only that predictors cannot separate immune from developmental *RLKs/RLPs*. Even that is weakened by R01-1 to R01-4.
- **Why it matters:** The title and conclusion tell FPS readers that predictors "do not identify immune function". An NLR-focused breeder would read this as saying NLR predictions are uninformative, which the data do not show. What the data do show is that architecture is sufficient for NLR calls, and that any added value over NLRtracker or NLR-Annotator is untested.
- **Fix:** Limit the claim to cell-surface receptors in title, abstract and conclusion (e.g. "...recognise receptor architecture: they do not distinguish immune from developmental receptor kinases"). State explicitly that the immune-vs-non-immune question for NLRs cannot be posed with current labels, and why.
- **Needs experiment:** n

### R01-6 (MAJOR): what counts as an "R protein" and how PRGminer is framed
- **Location:** Introduction paragraph 2; Results E1 and "Consequences at proteome scale"; Figure 6; Discussion paragraphs 1 and 4.
- **Evidence:**
  - PRGminer and its PRGdb-derived training labels define R-gene classes by architecture (CNL, TNL, RLK, RLP, kinase, etc.). Calling BRI1 "R" therefore follows PRGminer's own definition of the label space and is not a hidden failure. The manuscript should say so and evaluate the Phase II class output.
  - In the Arabidopsis analysis, 624 of the 1,150 calls labelled "without receptor architecture" (54%) have a kinase domain (from `data/interim/arabidopsis.domtbl`). They include BIK1, PBS1, PBL1 and RIPK, which are genuine immune components (PBS1 is the RPS5 guardee), and some will be single-pass RLKs missed by the TM heuristic. Pto, a cloned R gene, is a kinase without a receptor.
  - Many cloned R genes are not receptors at all: Pto, Rpg1, WKS1/Yr36, Lr34 (ABC transporter), executors Bs3 and Xa27, recessive mlo and xa13. This probably explains much of the 59% PRGdb sensitivity.
- **Why it matters:** "62% of all calls are non-receptor proteins" reads as a false-positive rate to a plant pathologist, but a large part of it is immune kinases. The base-rate argument is also stated without any estimate of how many receptors per proteome are immune.
- **Fix:** Split the "none" class in Figure 6 into kinase-domain and other proteins, and name known immune kinases among the calls. Discuss non-receptor R genes and break down PRGdb sensitivity by PRGdb class. Report PRGminer Phase II classes on N_dev. Compare candidate counts with NLRtracker or NLR-Annotator, which are cited but not run.
- **Needs experiment:** y (re-analysis of existing outputs; NLRtracker run)

### R01-7 (MODERATE): evidence filtering, a code bug and over-broad GO terms
- **Location:** `src/rprot/build_sets.py` (`q = lambda f: set(...["GENE PRODUCT ID"])`); Methods "Positive sets".
- **Evidence:**
  - The QUALIFIER column is ignored, so Q9FT77 and Q9SN38 are positive purely on NOT annotations.
  - ECO:0000269 descendants include IEP, so Q9C5Q9 is positive on expression alone. DATASETS.md acknowledges IEP for developmental terms only.
  - The descendant set includes regulation terms (GO:0045089, GO:0062207, GO:1905034), which admit regulators rather than receptors.
  - GO:0098542 also covers defence against insects and parasitic plants (CuRe1 A0A3Q7HJG4 and PP2-A5). These may be legitimate, but the text says "immune receptors".
- **Fix:** Filter out NOT qualifiers. Exclude IEP (and probably IPI) for both classes. Decide whether regulation terms count, and state the decision. Report how many positives each rule removes. Add a unit test.
- **Needs experiment:** y

### R01-8 (MODERATE): the architecture caller is too crude for receptor classification
- **Location:** Methods "Domain architecture"; `tmhmm_like()`.
- **Evidence:** A single Kyte–Doolittle window ≥1.6 outside residue 40 is used, with no signal-peptide model. It produced TONSOKU (Q6Q4D0) as an LRR-RLP. Plant LysM motifs fall below Pfam GA (OsCERK1 A0A0P0XII1 and MtNFP Q0GXS4 become "none"). RefPlantNLR members (DSC2, CHS1, TN2, Pb1) are classed as TIR-only or none. The paper also states that the Pfam rule scores 1 "by construction", although Pb1 has arch "none".
- **Fix:** Use DeepTMHMM or Phobius together with SignalP 6, NLRtracker for NLRs, and InterProScan (with SMART LysM) for ectodomains. Report agreement with the current calls and correct the misassignments.
- **Needs experiment:** y

### R01-9 (MODERATE): below-chance AUROCs are interpreted biologically
- **Location:** Results "That stability did not reflect immune function" ("Values below 0.5 mean that developmental receptors received higher R scores"); Table 4 (RF 0.324, CI 0.219–0.513).
- **Evidence:** With 15 clusters and six positive-only and four negative-only clusters (R01-4), grouped CV leaves training folds with shifted class priors and missing subfamilies. AUROC well below 0.5 is a known artefact of this setting and says nothing about developmental receptors looking "more immune".
- **Fix:** Add a cluster-respecting label-permutation null (permute labels across clusters while keeping cluster structure) and report where each AUROC sits in it. Remove the biological reading of values below 0.5.
- **Needs experiment:** y

### R01-10 (MODERATE): the abstract and conclusion overclaim compared with the results
- **Location:** Abstract ("no method was better than chance (AUROC 0.28–0.53)"; "do not identify immune function"); Conclusion.
- **Evidence:**
  - The 0.28–0.53 range comes from the post-hoc exploratory analysis, but the abstract does not label it exploratory.
  - In E3, the BLAST development interval excludes 0.5 (0.566–0.836). On the locked subset, ESM2-35M reaches 0.909 and BLAST 0.803.
  - The Discussion itself concedes that a functional signal "cannot be decided".
- **Fix:** Label the exploratory analysis in the abstract. Report the E3 BLAST and locked results there, and replace "do not identify" with "show no reliable evidence of identifying, with current labels".
- **Needs experiment:** n

### R01-11 (MODERATE): N_dev is narrow and Arabidopsis-dominated
- **Location:** Table 1; Methods "Negative tiers".
- **Evidence:** 60/68 N_dev proteins are Arabidopsis, with 7 from rice and 1 from petunia. There are 13 clusters, and one (Q9LYN8) holds 30 of the 57 proteins in the development E3 set. Six of the 68 are pollen PRKs. The immune positives come from a different spread of species (tomato EIX1/2 and CuRe1, rice Pik/RGA).
- **Why it matters:** Species and subfamily confound function. A model can learn "Arabidopsis LRR-XI/XIII" vs the rest.
- **Fix:** Report species and LRR-RLK subfamily (Shiu–Bleecker) for both classes, and add an Arabidopsis-only E3 sensitivity analysis.
- **Needs experiment:** y

### R01-12 (MINOR): Brabham et al. 2025 is misrepresented
- **Location:** Discussion paragraph 4 ("for example expression in response to infection (Brabham et al., 2025)").
- **Evidence:** Brabham et al. showed that functional NLRs tend to be highly expressed in *uninfected* tissue, which is a steady-state expression signature, not induction by infection.
- **Fix:** Reword this sentence.
- **Needs experiment:** n

### R01-13 (MINOR): internal numerical inconsistencies
- **Location:** Abstract (67/68 = 98.5%) vs Results ("67 of 68 ... (99%)"). Results "29 non-NLR immune receptors" (Figure 3D) vs E3 "28 immune", where the extra protein is RefPlantNLR TN2, an NLR-family protein. The pre-registration RQ4 says "32 immune vs 68 developmental".
- **Fix:** Harmonise the figures and explain the 29 vs 28 difference (or remove TN2, per R01-4).
- **Needs experiment:** n

### R01-14 (MINOR): missing domain literature and tools
- **Location:** Introduction and Discussion.
- **Evidence:** There is no citation to Kourelis and van der Hoorn (2018, Plant Cell, "Defended to the nines"), the standard classification of cloned R-gene mechanisms including non-receptor R genes. Also missing: Ngou, Ding and Jones (2022) on PRR–NLR cooperation; RGAugury (Li et al. 2016) and DRAGO2/3 (Osuna-Cruz et al. 2018; Calle García et al. 2022), which are architecture-based R-gene annotators and the obvious "no-learning" comparators; and the literature on SERK/BAK1 and BIR co-receptors (e.g. Ma et al. 2016; Hohmann et al. 2018).
- **Fix:** Add these citations and position the paper relative to them.
- **Needs experiment:** n

## Section 2 checklist (REVIEW/real_reviewer_patterns.md)

| # | Item | Status in manuscript |
|---|---|---|
| 1 | Incremental novelty | Partly. Shortcut learning on architecture is expected, and PRGminer's label space is architecture-based by design (R01-6). The value lies in documenting it rigorously. |
| 2 | Missing prior work/tools | Yes (R01-14). DRAGO, RGAugury and Kourelis and van der Hoorn 2018 are absent. |
| 3 | Practical utility unclear | Mostly addressed; the "receptor inventory" advice is actionable. |
| 4 | Benchmark paper must give guidelines | Addressed (three checks), but see R01-4 on what the matched negatives can and cannot test. |
| 5 | Ground-truth quality | **Failed** (R01-1, R01-2, R01-7). |
| 6 | Negatives not truly negative | **Partly failed**: dual-function and paralogue splits (R01-3), TONSOKU (R01-8). |
| 7 | Taxonomic bias | Not quantified (R01-11). |
| 8 | Unrealistic class balance | Proteome analysis given, but PPV not estimated (R01-6). |
| 9 | Curation documentation | Code is clear; the per-protein evidence table is missing. |
| 10 | Homology leakage | Addressed (30% clusters), but kinase-domain-driven clustering (R01-4). |
| 11 | Stratify by identity to training | **Missing.** No per-identity-bin results. |
| 12 | Hyperparameter selection | Tuned once per protocol on development data, disclosed. Acceptable. |
| 13 | Pretraining overlap (ESM2) | Acknowledged. |
| 14 | Non-sequence leakage | Paralogue and tandem pairs across classes (RLP2/RLP3, SERKs) not discussed. |
| 15 | Simple baselines | BLAST, Pfam and length are present. NLRtracker/NLR-Annotator not run. |
| 16 | SOTA competitors | Only PRGminer released; prPred, PlantDRPpred and DRPPP are re-implemented, not run as released. |
| 17 | Like-for-like comparisons | Mostly fine. |
| 18 | Competitor misconfigured | PRGminer Phase II not evaluated (R01-6). |
| 19 | Ablations | Length and architecture ablations are present. |
| 20 | Error bars/tests | Present. |
| 21 | Metrics | AUROC/AUPRC only; no MCC or per-subclass metrics (R01-4). |
| 22 | UMAP claims | N/A. |
| 23 | Underpowered | Yes for E3, but partly self-inflicted (R01-2). |
| 24 | External benchmark | PRGdb used; no breakdown by class (R01-6). |
| 25 | Wet-lab validation | Not required for this genre. |
| 26 | OOD | N/A. |
| 27 | Deployment conditions | Arabidopsis proteome done; the interpretation of "none" calls is flawed (R01-6). |
| 28 | Biological insight/error analysis | **Missing.** No list of which immune and developmental receptors are confused, and no case studies (R01-1, R01-4). |
| 29 | Circularity | The Pfam rule vs Pfam-defined negatives is acknowledged. |
| 30 | Uncertainty/confidence | PRGminer probabilities not analysed. |
| 31 | Code/data availability | Good (repository, splits). |
| 32 | Methods under-specified | TM heuristic and GO qualifier handling not described (R01-7, R01-8). |
| 33 | Usability | N/A. |
| 34 | Overclaiming | **Yes** (R01-5, R01-10). |
| 35 | Clarity/terminology | "Immune receptor" is used for co-receptors and regulators; "non-NLR" includes TIR/TN proteins (R01-4, R01-13). |

## Significance for Frontiers in Plant Science readers

The PRGminer observation and the guidelines for developers are useful and fit the journal. Many FPS papers apply R-gene predictors to new genomes, and a clear demonstration that these tools return receptor inventories is worth publishing. The stronger, more interesting claim is that even architecture-matched training cannot recover immune function. Readers will cite that claim, and at present it rests on labels a receptor biologist would not accept. If the authors curate the labels, analyse within families and narrow the claim to surface receptors, the paper could become a solid benchmark contribution. Without those changes the E3 conclusion is not reliable.

## Scores (1–10)

- Novelty: 4
- Rigour: 3
- Statistics: 5
- Reproducibility: 8
- Clarity: 6
- Journal fit: 7

## Recommendation

**Major revision.** Without R01-1 to R01-5 addressed, I would recommend rejection. The PRGminer result (E1) holds independently of the label problems. The claims about immune function (E2-decomposition, E3, title, abstract and conclusion) need relabelling, a re-analysis and narrower wording.
