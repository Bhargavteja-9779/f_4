# Review R00: Chief Editor desk check (round 0)

Journal: Frontiers in Plant Science. Article type: Original Research.
Manuscript: "Plant resistance-protein predictors recognise receptor architecture, not immune function".
Materials read: manuscript/manuscript.md, Final_Manuscript.pdf (first page), Final_Manuscript.docx (structure only), figures/*.png and *.tiff, tables/*, supplementary/*, results/statistics.json, results/test_access_log.csv, experiments/PREREGISTRATION.md, data/DATASETS.md, data/processed/rprot_proteins.tsv, external/PRGminer/README.md, journal_selection/author_guidelines.md and selected_journal.md, REVIEW/real_reviewer_patterns.md, and manuscript/AUTHOR_VERIFICATION_CHECKLIST.md. I did not read STATE/, benchmark/ or any earlier reviews.

## 1. Desk decision summary

**Decision: return to the authors without review (technical and validity return). This is not a scope rejection.** The topic fits the journal. The study asks a plant-immunity question: do sequence-based R-protein predictors detect immune function or receptor architecture? It uses experimentally labelled NLRs and receptor kinases, and it applies a predictor that was published in this journal (PRGminer; Duhan and Kaundal, 2025) to a plant proteome. The appropriate section is Plant Bioinformatics, or alternatively Plant Pathogen Interactions.

The manuscript cannot be sent to reviewers in its current form, for two reasons:

1. **Its central claim contradicts its own pre-registered decision rule (FATAL, R00-1).** The pre-registration (experiments/PREREGISTRATION.md line 56) says that RQ4 "discrimination exists" if the 95% cluster-bootstrap CI of the best model's AUROC excludes 0.5 on the locked test. On the locked test, two methods meet that rule:
   - ESM2-35M: AUROC 0.909, CI 0.676–1.000.
   - BLAST nearest neighbour: AUROC 0.803, CI 0.712–0.955.

   (Sources: results/statistics.json `E3_locked`; supplementary/tableS3_e3_locked.csv.)

   The manuscript instead calls these values "descriptive, as pre-registered". It never states the RQ4 rule, and its title, abstract and conclusion say that no method identifies immune function. The later deviation entry (line 67, "treated as descriptive") does not remove line 56, and the manuscript does not report that conflict. Whatever the correct reading, a reviewer comparing the pre-registration with the paper will treat this as selective reporting.
2. **The submission is incomplete (FATAL, R00-2).** The following are still placeholders:
   - authors, affiliations and corresponding author;
   - CRediT roles;
   - Funding;
   - the repository URL and Zenodo DOI in the Data Availability Statement.

   Frontiers' technical check returns manuscripts like this before an editor is assigned.

A third item is also mandatory before review: the generative-AI disclosure is missing from Materials and Methods (R00-3). It appears only in the Acknowledgements, yet the AI was used for study design, code, analysis and drafting.

## 2. Checklist against journal requirements

| Item | Requirement (author_guidelines.md) | Status |
|---|---|---|
| Scope | Plant-biology focus, not pure ML | **Pass, with a caveat.** The plant-immunity framing is clear. The biological analysis is thin: there is no error analysis of which receptors drive the signal or which PRGdb genes are missed (R00-13). |
| Specialty section | — | **Fail (internal).** journal_selection/selected_journal.md and author_guidelines.md target "Plant Breeding", with a stale rationale about genomic selection and conformal prediction from another project. It should be Plant Bioinformatics or Plant Pathogen Interactions (R00-14). |
| Article type | Original Research, ≤12,000 words | Pass. The main text is about 3,830 words. |
| First page: word count, figure and table counts | Required | Pass in PDF and DOCX ("Word count (main text): 3,830; Figures: 6; Tables: 5"). |
| Section order | Abstract, Introduction (no subheadings), M&M, Results, Discussion | Pass. A Conclusion follows the Discussion, which is allowed. |
| Abstract | Single paragraph, ≤350 words, no references, minimal abbreviations | Pass on length (295 words) and form. It uses many abbreviations (R, NLR, CNN, SVM, ESM2, BLAST, AUROC, CI). It presents a post-hoc exploratory result as a headline finding without labelling it (R00-7). |
| Keywords | 5–8 | Pass (8). |
| Data availability | Repository and accession or DOI | **Fail.** REPOSITORY_URL_PLACEHOLDER and DOI_PLACEHOLDER (R00-2). |
| Ethics | Statement that none was required | Pass. |
| Author contributions (CRediT) | Required | **Fail.** Placeholders (R00-2). |
| Funding | Required | **Fail.** Placeholder (R00-2). |
| Conflict of interest | Required | Pass. |
| Generative AI | Name, version, model and source, in Acknowledgements **and Methods** | **Partial.** The Acknowledgements statement is present. It is absent from Methods, gives no Claude Code version or model identifier, and the prompts and logs are not deposited as supplementary material (R00-3). |
| Figures | 85/180 mm, 300 dpi, RGB TIFF/JPEG, panels (A),(B), cited in order | **Fail.** Fig. 1 text overflows its boxes. Figs 1 and 4 are never cited. Fig. 5 is cited before Fig. 4. TIFFs are RGBA. Figs 1 and 5 are 147 mm and 95 mm wide (R00-9). |
| Tables | Editable, at the end | Pass (5 Word tables in the DOCX). The captions point to internal CSV paths (R00-19). |
| Reference style | Frontiers Harvard author-year | **Partial.** In-text citations are author-year. The list format is not Frontiers style and contains factual errors (R00-10). |
| Scope statement and cover letter | ~200-word scope statement requested at submission | **Missing** from the repository (R00-14). |
| Plagiarism and self-overlap | — | Low to moderate risk. The repository holds data from an unrelated genomic-selection project, and the checklist mentions sibling projects f_1–f_3. A similarity check against sibling manuscripts is required (R00-15). |

## 3. Validity: is the work sound enough to send to review?

The benchmark design is sound for the journal. It has:
- identity-clustered (30%) cross-validation with a locked test set and a logged single access (2 log lines, one release commit);
- three negative tiers;
- untrained architecture and length baselines;
- BLAST and ESM2 baselines;
- a test of the released tool unchanged.

The core descriptive observation is robust. PRGminer calls 67 of 68 developmental receptors and 705 of 729 receptor-architecture proteins in Arabidopsis R proteins. Detecting architecture is enough to score ≥0.98 AUROC against generic proteins.

The headline interpretation ("not immune function") is not yet supported. The problems are as follows:

- **Pre-registration conflict (R00-1).** See Section 1.
- **PRGminer's label definition.** The released PRGminer defines its R class through PRGdb categories. These include kinase (KIN), RLK, LYK, LECRK and RLP classes (external/PRGminer/README.md, Phase II classes). Calling BRI1 an "R protein" is therefore the tool's designed behaviour, not a model failure. The paper must say so, or reviewers will consider the critique unfair (R00-4).
- **Released model not checked against published performance.** The authors do not show that the released v0.2.0 TFLite model reproduces the published accuracy. Its 59% sensitivity on PRGdb reference R genes, which are probably part of its own training source, needs an explanation: either the model or encoding is misconfigured, or PRGdb includes non-receptor R genes (Mlo, Xa13, Hm1 and similar). A breakdown by architecture would settle this (R00-4).
- **"Architecture-matched" is matched only at the coarse non-NLR level.**
  - Developmental receptors: 52 of 68 are LRR-RLKs, they fall in only 13 clusters, and 60 of 68 are from Arabidopsis.
  - Non-NLR immune positives: a mix of LRR-RLK (12), LRR-RLP (9), lectin-RLK (6), LysM-RLK (4) and others.

  Below-chance AUROCs (random forest 0.324, length 0.28 in E2-matched) are what one expects from subclass composition differences and from leave-cluster-out cross-validation with few, label-pure clusters (anti-learning). The paper reads them as "no signal" without a permutation null (R00-5, R00-6).
- **Overclaims.** Several statements go beyond the numbers (R00-7):
  - "lost most of their apparent ability" — the random forest went from 0.913 to 0.846, BLAST from 0.927 to 0.836, and ESM2 stayed unchanged.
  - "not separable by any method beyond chance" — the BLAST development CI excludes 0.5.
  - "the release run reproduced the development conclusions" — the locked N_dev AUROC for the SVM is 0.726 versus 0.520 in development.

These problems are fixable mostly by reframing and by cheap analyses on existing scores: permutation nulls, LRR-RLK-only strata, and a PRGminer sanity run. The underlying data and code look adequate for a revised submission.

## 4. Real-reviewer-pattern checklist (REVIEW/real_reviewer_patterns.md Section 2)

| # | Pattern | Status in manuscript |
|---|---|---|
| 1 | Incremental or wrapper | Addressed. Framed as re-evaluation with recommendations. |
| 2 | Missing prior work | Mostly addressed. NLR-Annotator, NLRtracker, RefPlantNLR, PRGdb, Resistify and PlantNLRatlas are cited. DRAGO2/3 and NLGenomeSweeper are not cited. |
| 3 | Practical utility | Addressed (receptor-inventory advice, three developer checks). |
| 4 | Benchmark guidelines | Addressed (three checks in the Discussion). |
| 5 | Label quality | Partly. GO experimental evidence is used. "No immune annotation" does not mean no immune role. Discussed only briefly. |
| 6 | Negative set too easy or undocumented | Addressed by the tiers. Similarity of positives and negatives is not shown (no nearest-identity histogram). |
| 7 | Taxonomic bias | **Weak.** 60/68 N_dev and 44/54 immune receptors are from Arabidopsis. Mentioned only in general terms in the limitations; no quantification or held-out-species test (R00-13). |
| 8 | Unrealistic class balance | Partly. Proteome analysis is done and AUPRC is reported for N_gen. No precision at proteome prevalence for the retrained models. |
| 9 | Dataset documentation | Adequate. |
| 10 | Homology leakage | Addressed (30% clusters; locked set). |
| 11 | Stratify by identity to training set | **Missing.** No identity-bin stratification and no max-identity histogram. |
| 12 | Tuning on test | Addressed. Tuning is done once per protocol on development data; this deviation is disclosed. |
| 13 | Pretraining overlap | Acknowledged (ESM2/UniRef). PRGminer's training overlap with the positives and PRGdb is not verified (R00-4). |
| 14 | Non-sequence leakage | Not discussed (paralog families across species within clusters). Minor. |
| 15 | Simple baselines | Addressed (length, Pfam rule, BLAST). |
| 16 | SOTA competitors | **Partial.** Only PRGminer is run as released. prPred, PlantDRPpred, NLRtracker, NLR-Annotator and Resistify are not run on the same sets (R00-11). |
| 17 | Like-for-like comparisons | Addressed (same splits and budget). The DPC-CNN runs on one seed only (disclosed). |
| 18 | Competitor misconfigured | **Risk.** The released model is not checked against published performance (R00-4). |
| 19 | Ablations | Partial. Architecture and length are decomposed; there are no feature ablations. Acceptable. |
| 20 | Statistics, error bars | Present. Seeds are treated as replicates in the Wilcoxon tests, and bootstrap p = 0 is reported (R00-12). |
| 21 | Metrics | AUROC dominates. MCC and precision at an operating point are missing for the retrained models. Minor. |
| 22 | UMAP claims | Not applicable. |
| 23 | Underpowered | **Major.** E3 has 15 clusters; the locked E3 subset has 5 clusters (R00-5, R00-6). |
| 24 | External benchmark | Partial. The PRGdb set is filtered at <90% identity, so it is not independent (R00-18). |
| 25 | Wet-lab validation | None. Acceptable for a benchmark paper; should be stated. |
| 26 | Out-of-distribution | Partial. |
| 27 | Deployment | Addressed (Arabidopsis proteome). |
| 28 | Biological insight and error analysis | **Weak** (R00-13). |
| 29 | Circularity | Acknowledged. The Pfam rule scores 1 by construction. |
| 30 | Confidence | PRGminer's score distribution is not shown (only the 0.5 threshold). Minor. |
| 31 | Code and data | **Fail at submission.** No repository URL (R00-2). |
| 32 | Methods under-specified | Partly. Tool versions are missing (R00-16). |
| 33 | Usability | Not applicable (no new tool). |
| 34 | Overclaiming | **Major** (R00-1, R00-7). |
| 35 | Clarity and limitations | A limitations paragraph is present. Some counts are inconsistent (R00-17). |

## 5. Issues

### R00-1 (FATAL): The central claim contradicts the pre-registered RQ4 decision rule
- **Location:** Title; Abstract; Results "Immune and developmental receptors…"; Conclusion; Metrics and statistics (rule omitted); experiments/PREREGISTRATION.md lines 56 and 67.
- **Evidence:**
  - The pre-registration's rule is: "discrimination exists" if the best model's locked-test 95% cluster-bootstrap CI excludes 0.5.
  - Locked results meet it: ESM2-35M 0.909 (0.676–1.000) and BLAST 0.803 (0.712–0.955).
  - The manuscript says "We read these locked-test values as descriptive, as pre-registered", lists only the H1–H3 rules, and concludes that no method identifies immune function.
- **Why it matters:** This is selective reporting of a pre-registered outcome. The first reviewer to open the pre-registration will see it, and it undermines the title.
- **Fix:**
  - State the RQ4 rule in the Methods and report that it was met on the locked test.
  - Explain the later "descriptive" deviation, including its date and the fact that line 56 was never retracted.
  - Discuss why the result is fragile (5 clusters, 6 versus 11 proteins).
  - Retitle and soften the claim, for example: "…recognise receptor architecture; evidence for immune-function signal is weak and underpowered".
- **New experiment:** n.

### R00-2 (FATAL): Incomplete submission: placeholders throughout
- **Location:** Title page; Author Contributions; Funding; Data Availability Statement.
- **Evidence:** AUTHOR_1/2, AFFILIATION_PLACEHOLDER, CORRESPONDING_AUTHOR_PLACEHOLDER, FUNDING_PLACEHOLDER, REPOSITORY_URL_PLACEHOLDER, DOI_PLACEHOLDER.
- **Why it matters:** The manuscript fails the Frontiers technical check. Reviewers cannot access the code or data.
- **Fix:**
  - Complete all fields.
  - Make the repository public, or give a private reviewer link, before submission.
  - Mint the Zenodo DOI now rather than "on acceptance".
- **New experiment:** n.

### R00-3 (MAJOR): Generative-AI disclosure is missing from Methods and incomplete
- **Location:** Materials and Methods (Software and hardware); Acknowledgments.
- **Evidence:**
  - Frontiers requires disclosure in the Acknowledgements and in the Methods "if applicable". The AI was used for design, code, analyses and text, so it is applicable.
  - The Methods do not mention it.
  - The version given is only "Claude Opus 5.5 … Claude Code". There is no model identifier and no Claude Code version.
  - The logs are said to be "in the code repository", which is not yet available.
- **Why it matters:** It is a mandatory statement. The extent of AI involvement will draw editorial scrutiny of authorship accountability.
- **Fix:**
  - Add a Methods paragraph naming the tool (Claude Code, version x.y.z), the model (Claude Opus 5.5, model ID claude-opus-5-5) and the source (Anthropic).
  - Say exactly which steps the AI performed and how humans verified each one.
  - Deposit the prompts and logs as supplementary material or with the Zenodo record.
- **New experiment:** n.

### R00-4 (MAJOR): Fairness and configuration of the PRGminer assessment
- **Location:** Results "The released PRGminer model calls developmental receptors R proteins"; Discussion; Limitations.
- **Evidence:**
  - PRGminer's own class scheme (README Phase II: CNL, KIN, LYK, LECRK, RLK, RLP, TIR, TNL) defines kinases, RLKs and RLPs as R-gene classes. Calling BRI1, CLV1 and ERECTA-family proteins "R" is therefore the tool's designed behaviour.
  - The released v0.2.0 TFLite model is never shown to reproduce the published accuracy.
  - PRGminer called only 38 of 64 PRGdb reference R genes (59%), although PRGdb is the probable source of its training data.
- **Why it matters:** These points match reviewer patterns #13 and #18 (competitor misconfigured or misinterpreted). The paper criticises a tool published in this journal.
- **Fix:**
  - State explicitly that PRGminer's positive class is defined by architecture, and reframe H1 as a property of the label definition shared by the field.
  - Run the released model on a published PRGminer example or test set, and report agreement with the paper.
  - Break the PRGdb misses down by architecture class (non-receptor R genes such as Mlo, SWEET/Xa13 and Hm1 should not count against an RLK/NLR detector).
  - Consider contacting the PRGminer authors (checklist item 7).
- **New experiment:** y (small analysis).

### R00-5 (MAJOR): The "architecture-matched" contrast is not matched at subclass level, and taxonomy is confounded
- **Location:** Results (Figure 3D, E3/Figure 5); Table 1.
- **Evidence:**
  - N_dev contains 52 of 68 LRR-RLKs in 13 clusters, and 60 of 68 are from Arabidopsis.
  - Non-NLR immune positives are LRR-RLK 12, LRR-RLP 9, lectin-RLK 6, LysM-RLK 4 and others.
  - The below-chance AUROCs (0.28–0.35) and length's 0.67 can arise from subclass and length composition alone.
- **Why it matters:** The conclusion that function is not identified rests on this contrast.
- **Fix:**
  - Report E2-matched and E3 within LRR-RLK (and LRR-RLP) strata only.
  - Report lengths and cluster counts per subclass and class.
  - Add a subclass-plus-length logistic baseline as the null to beat.
- **New experiment:** y.

### R00-6 (MAJOR): E3 is underpowered and the below-chance AUROCs are not explained
- **Location:** Results E3; Table 4; Figure 5; Supplementary Table S3.
- **Evidence:**
  - There are 15 clusters in development and 5 in the locked subset.
  - Random forest pooled AUROC is 0.324 (CI 0.219–0.513).
  - Leave-cluster-out CV with few label-homogeneous clusters is known to produce systematically below-chance AUROCs. No label-permutation null under the same CV is shown.
  - A cluster bootstrap with 5 clusters gives unreliable CIs.
- **Why it matters:** Without a null distribution, both "no signal" and "signal" (R00-1) are uninterpretable.
- **Fix:**
  - Run a permutation test that permutes labels at cluster level and keeps the same CV, at least 1,000 times, and report the null AUROC distribution for each method.
  - Report a power estimate, i.e. the minimal detectable AUROC.
  - Describe the locked E3 CIs as unreliable.
- **New experiment:** y (cheap).

### R00-7 (MAJOR): Overclaiming and statements that contradict the tables
- **Location:** Abstract; Discussion paragraph 1; Results "Locked test set"; Conclusion.
- **Evidence:**
  - "Retrained composition models lost most of their apparent ability to reject developmental receptors": random forest 0.913 to 0.846, BLAST 0.927 to 0.836, ESM2 0.94 unchanged (Table 3).
  - "immune receptors were not separable by any method beyond chance": the BLAST E3 development CI of 0.566–0.836 excludes 0.5.
  - "The release run reproduced the development conclusions": the locked N_dev AUROC for the SVM is 0.726 versus 0.520 in development, and E3 locked ESM2-35M is 0.909.
  - The abstract headline ("no method was better than chance, AUROC 0.28–0.53") is a post-hoc exploratory analysis and is not labelled as such. Its range includes the untrained length model.
- **Fix:**
  - Rewrite these sentences to match the numbers.
  - Label exploratory results as such in the abstract.
  - Quantify the drops rather than characterising them.
- **New experiment:** n.

### R00-8 (MODERATE): The literature-audit claim is unsupported and cites an internal file path
- **Location:** Introduction paragraph 3.
- **Evidence:** "In a full-text audit of 16 recent Frontiers in Plant Science articles … (benchmark/rubric_scores.csv), none used identity-clustered splits…". No method, selection criteria or list of articles is given, and the evidence is an internal file.
- **Why it matters:** This is an empirical claim about the journal's own papers with no verifiable basis. Editors will query it.
- **Fix:** Either remove it, or add a Supplementary Methods section and table (search query, inclusion criteria, the 16 DOIs, coding rubric, coder) and cite that table.
- **New experiment:** n.

### R00-9 (MODERATE): Figures do not meet the journal's rules or are not cited
- **Location:** Figures 1–6; Results text.
- **Evidence:**
  - Figure 1's text overflows and overlaps its boxes and arrows, so it is unreadable.
  - Figures 1 and 4 are never cited in the text.
  - Figure 5 is cited before Figure 4.
  - All TIFFs are RGBA (Frontiers requires RGB).
  - Figures 1 and 5 are 147 mm and 95 mm wide (should be 85 or 180 mm).
  - Figure 3's x-axis starts at 0, which hides differences of about 0.01 in panels A and B. This is acceptable but could be noted.
- **Fix:**
  - Redraw Figure 1.
  - Cite every figure in order, renumbering if needed.
  - Export as RGB TIFF at 85 or 180 mm and 300 dpi.
- **New experiment:** n.

### R00-10 (MODERATE): The reference list is not in Frontiers style and contains errors
- **Location:** References.
- **Evidence:**
  - The format is "Altschul S (1997)" rather than Frontiers' "Altschul, S. F., Madden, T. L., … (1997). Title. *J. Abbrev.* 25, 3389–3402. doi:".
  - Altschul 1997 lists one author; in-text says "et al.".
  - Duhan has two authors, so in-text should read "Duhan and Kaundal, 2025", not "Duhan et al.".
  - The Gómez-Gómez and Boller title is truncated to "FLS2.".
  - The Jones and Dangl title is missing "The".
  - The Cesari 2014 title contains mojibake ("â€œintegrated decoyâ€").
  - The Clark 1997 title reads "CLAVATA1Gene".
  - The Song 1995 entry has a line break inside the title.
  - Rafailidis 2026 has an empty source ("**") and no preprint server.
  - Holm 1979 is in a different format.
  - Paszke is cited as arXiv rather than NeurIPS.
  - Years do not match volumes:
    - UniProt (2024, but vol. 53 = 2025, title "in 2025");
    - Paysan-Lafosse (2024 / 53 = 2025);
    - Martin (2022 / 51 = 2023);
    - Calle García (2021 / 50 = 2022);
    - Gahlot (2024 / 25 = 2025);
    - Wang 2021b (vol. 22 = 2022).
  - Hugging Face transformers is used but not cited.
  - DRAGO2/3 and NLGenomeSweeper are not cited.
- **Fix:** Reformat to the Frontiers Harvard style (for example with the Frontiers CSL file), correct each item, and re-verify the DOIs.
- **New experiment:** n.

### R00-11 (MODERATE): Comparators are incomplete
- **Location:** Methods (Predictors); Results.
- **Evidence:**
  - Only PRGminer is run as released. prPred and PlantDRPpred (both available as web servers or standalone tools) are only re-implemented.
  - NLRtracker, NLR-Annotator and Resistify, which the Discussion recommends as the alternative, are not run on the benchmark.
- **Why it matters:** This is reviewer pattern #16. The paper's practical recommendation ("use annotation tools") is untested.
- **Fix:**
  - Run at least one released annotation tool (NLRtracker or Resistify) on the benchmark and proteome, and report its calls on N_dev, N_gen and the positives.
  - Run released prPred or PlantDRPpred where possible.
- **New experiment:** y.

### R00-12 (MODERATE): Statistical procedures need tightening
- **Location:** Metrics and statistics; Results (Wilcoxon, Holm p = 0.012); statistics.json E2_dev_bootstrap.
- **Evidence:**
  - The Wilcoxon signed-rank test over 10 CV seeds treats reshuffles of the same data as independent replicates. Its p-value reflects partition variance, not generalisation, and 0.002 is simply the minimum achievable p-value at n = 10.
  - Bootstrap p-values of 0.0 are stored and reported.
  - The H2 rule (generic negatives under random splits versus developmental receptors under cluster splits) confounds the negative tier with the split protocol, so it is satisfied by the harder negatives alone.
- **Fix:**
  - Use the cluster bootstrap for protocol differences, or report the seed analysis descriptively.
  - Report p < 1/2000 instead of 0.
  - Report the protocol effect within each tier separately, and acknowledge the H2 confound.
- **New experiment:** n.

### R00-13 (MODERATE): Thin plant-biological analysis and taxonomic bias
- **Location:** Results; Discussion.
- **Evidence:**
  - There is no error analysis of which immune or developmental receptors drive the BLAST and ESM2-35M signal in E3.
  - There is no analysis of which PRGdb R genes are missed, or of what the 1,150 non-receptor Arabidopsis calls are (kinases? P-loop NTPases?).
  - 60 of 68 developmental and 44 of 54 non-RefPlantNLR immune receptors are from Arabidopsis, which is not quantified in the text.
- **Why it matters:** Plant-biology insight is what distinguishes this paper from a pure ML benchmark in the editor's scope assessment. It matches reviewer pattern #28.
- **Fix:**
  - Add a short error-analysis table: top-scoring developmental receptors and lowest-scoring immune receptors with their functions; PRGdb misses by class; Pfam composition of the non-receptor proteome calls.
  - Report species composition per set.
- **New experiment:** y (analysis of existing scores).

### R00-14 (MODERATE): Specialty section and submission documents
- **Location:** journal_selection/selected_journal.md; journal_selection/author_guidelines.md line 43.
- **Evidence:**
  - Both files name "Plant Breeding" as the target section, with a rationale about genomic selection, conformal prediction and multi-environment trials. This appears to be copied from another project.
  - No ~200-word scope statement or cover letter is present.
- **Why it matters:** Submitting to the wrong section sends the paper to the wrong handling editor and invites a scope query.
- **Fix:**
  - Select Plant Bioinformatics (alternatively Plant Pathogen Interactions).
  - Rewrite the selection rationale.
  - Write the scope statement and cover letter, including a fair-criticism note about PRGminer.
- **New experiment:** n.

### R00-15 (MINOR): Repository hygiene and self-overlap risk
- **Location:** data/processed/ (egs_bean/lentil/pine/rice/wheatG.npz, soynam.npz, wheat599.npz, summary.json); AUTHOR_VERIFICATION_CHECKLIST item 11.
- **Evidence:** The repository contains data from an unrelated genomic-selection project, and sibling projects exist.
- **Fix:**
  - Remove unrelated files from the deposited repository.
  - Run a similarity check (iThenticate or equivalent) against sibling manuscripts before submission, and declare any related submissions in the cover letter.
- **New experiment:** n.

### R00-16 (MINOR): Software versions are under-specified
- **Location:** Methods (Domain architecture, Predictors, Software).
- **Evidence:** The manuscript gives "HMMER 3" with no exact version. It gives no MMseqs2 release, no BLAST+ version, no ESM2 checkpoint identifiers (esm2_t6_8M_UR50D / esm2_t12_35M_UR50D) and no transformers or scikit-learn versions.
- **Fix:** Add exact versions and checkpoint IDs, in a supplementary table if needed.
- **New experiment:** n.

### R00-17 (MINOR): Numerical inconsistencies
- **Location:** Abstract versus Results; Methods versus Table 1/2.
- **Evidence:**
  - 67/68 is given as 98.5% in the Abstract but 99% in the Results and Discussion.
  - There are 29 non-NLR immune receptors in E2-matched but 28 in E3. The reason (TIR-only?) is not explained.
  - N_gen is described as a "10,000" sample, but 9,567 are used.
  - N_gen_len is described as "one negative per positive" (401), but n = 326 in Table 2.
- **Fix:** Harmonise the numbers and explain the exclusions.
- **New experiment:** n.

### R00-18 (MINOR): The external set is not independent
- **Location:** Methods (external set); Results.
- **Evidence:** PRGdb genes are kept if they are <90% identical to any benchmark protein. Close homologs of training positives therefore remain.
- **Fix:** Report external sensitivity also at <50% and <30% identity, or rename the set "near-external".
- **New experiment:** y (re-filter existing scores).

### R00-19 (MINOR): Internal file paths in the manuscript text
- **Location:** Introduction; Methods (Pre-registration); Table captions.
- **Evidence:** benchmark/rubric_scores.csv, experiments/PREREGISTRATION.md, results/test_access_log.csv and tables/*.csv appear in the text.
- **Fix:** Replace them with Supplementary File or Table numbers and the Zenodo DOI. Deposit the pre-registration with a timestamped DOI (OSF or Zenodo).
- **New experiment:** n.

### R00-20 (MINOR): Abstract abbreviations
- **Location:** Abstract.
- **Evidence:** It contains about eight abbreviations, while the guideline asks for minimal abbreviations.
- **Fix:** Spell out CNN and SVM, or drop the method list. Keep NLR and AUROC.
- **New experiment:** n.

## 6. Scores (1–10)

- Novelty: 6. A useful and timely re-evaluation; benchmark-critique papers are common.
- Rigour: 5. The design is strong, but the matched contrast is underpowered and the pre-registration conflict is unresolved.
- Statistics: 4. There is no permutation null, seeds are treated as replicates, and the CIs rest on 5–15 clusters.
- Reproducibility: 6. One-command pipeline, logged locked-test access and a pre-registration, but no accessible repository and incomplete software versions.
- Clarity: 6. Well written. Some overclaims, inconsistent numbers and a broken Figure 1.
- Journal fit: 7. A plant-immunity question in a journal that published the audited tool; needs more plant-biological analysis.

## 7. Recommendation

**Major revision.** At the desk this means: return to the authors before peer review; not a rejection.

Fix R00-1 and R00-2 (FATAL) and R00-3 before the manuscript is sent to reviewers. Also address R00-4 to R00-7, or reviewers are likely to recommend rejection for overclaiming and an unfair competitor assessment. There are 13 MAJOR or MODERATE issues, so the explanation required for fewer than five is not needed.
