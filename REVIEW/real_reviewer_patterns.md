# Real reviewer patterns for protein-function predictors, ML benchmarks and plant immune-receptor studies

Purpose: to anticipate what referees will say about a Frontiers in Plant Science Original Research paper that re-evaluates sequence-based plant R-protein predictors (e.g. PRGminer). The paper uses cluster-disjoint splits, domain-matched hard negatives (developmental RLKs), length-matched negatives, ESM2 embeddings, BLAST/Pfam baselines and a proteome-scale analysis.

Method: every report below was downloaded and read in full (or, for long Nature Communications files, every first-round report up to the authors' rebuttal). The sources were:
- the eLife API (`api.elifesciences.org/articles/<id>`, fields `publicReviews`, `decisionLetter`, `elifeAssessment`/`editorEvaluation`);
- the PLOS "Peer Review History" pages;
- the Nature Communications "Peer Review File" PDFs.

Reports that could not be retrieved were left out. These included PeerJ (HTTP 403), several PLOS articles with no published review history, BMC/Genome Biology (review page empty when fetched) and an eLife reviewed preprint that the API does not serve.

Two caveats:
1. For recent eLife papers that started as Reviewed Preprints, the API returns the *final* public reviews. These sometimes have weaknesses removed after revision, so the counts below are lower bounds.
2. For older eLife papers, the decision letter combines the reviewers' points. Some letters also include each reviewer's individual recommendations.

Counts are the number of the 30 reports (R1–R30) that raise a pattern. A report counts once per pattern.

---

## Section 1. Reports collected (n = 30)

| ID | Venue | Year | Title | Review URL |
|----|-------|------|-------|------------|
| R1 | eLife (Tools & Resources) | 2024 | Genome-scale annotation of protein binding sites via language model and geometric deep learning (GPSite) | https://elifesciences.org/articles/93695/peer-reviews |
| R2 | eLife | 2024 | Protein language model-embedded geometric graphs power inter-protein contact prediction (PLMGraph-Inter) | https://elifesciences.org/articles/92184/peer-reviews |
| R3 | eLife | 2026 | Squidly harnesses enzyme functional hierarchy and contrastive learning to efficiently predict catalytic residues from sequence | https://elifesciences.org/articles/108186/peer-reviews |
| R4 | eLife (Tools & Resources) | 2023 | ProteInfer, deep neural networks for protein functional inference | https://elifesciences.org/articles/80942/peer-reviews |
| R5 | eLife | 2023 | Rapid protein stability prediction using deep learning representations (RaSP) | https://elifesciences.org/articles/82593/peer-reviews |
| R6 | eLife (Tools & Resources) | 2021 | PARROT is a flexible recurrent neural network framework for analysis of large protein datasets | https://elifesciences.org/articles/70576/peer-reviews |
| R7 | eLife (Tools & Resources) | 2024 | Enhancing TCR specificity predictions by combined pan- and peptide-specific training, loss-scaling, and sequence similarity integration | https://elifesciences.org/articles/93934/peer-reviews |
| R8 | eLife (Tools & Resources) | 2026 | PPIscreenML is a method for structure-based screening of protein-protein interactions using AlphaFold | https://elifesciences.org/articles/98179/peer-reviews |
| R9 | eLife | 2024 | PPI-hotspotID for detecting protein–protein interaction hot spots from the free protein structure | https://elifesciences.org/articles/96643/peer-reviews |
| R10 | eLife | 2025 | Protein language model identifies disordered, conserved motifs implicated in phase separation | https://elifesciences.org/articles/105309/peer-reviews |
| R11 | eLife | 2019 | An N-terminal motif in NLR immune receptors is functionally conserved across distantly related plant species (MADA motif) | https://elifesciences.org/articles/49956/peer-reviews |
| R12 | eLife (Tools & Resources) | 2019 | Learning protein constitutive motifs from sequence data (RBMs) | https://elifesciences.org/articles/39397/peer-reviews |
| R13 | eLife | 2025 | Interpretable protein-DNA interactions captured by structure-sequence optimization (IDEA) | https://elifesciences.org/articles/105565/peer-reviews |
| R14 | eLife | 2023 | Generative power of a protein language model trained on multiple sequence alignments | https://elifesciences.org/articles/79854/peer-reviews |
| R15 | eLife | 2022 | Evolutionary gain and loss of a plant pattern-recognition receptor for HAMP recognition (INR, LRR-RLP) | https://elifesciences.org/articles/81050/peer-reviews |
| R16 | eLife (Tools & Resources) | 2025 | Structure-guided secretome analysis of gall-forming microbes offers insights into effector diversity and evolution | https://elifesciences.org/articles/105185/peer-reviews |
| R17 | eLife | 2024 | A novel bioinformatics pipeline for the identification of immune inhibitory receptors as potential therapeutic targets | https://elifesciences.org/articles/92870/peer-reviews |
| R18 | PLOS Biology | 2021 | RefPlantNLR is a comprehensive collection of experimentally validated plant disease resistance proteins from the NLR family | https://journals.plos.org/plosbiology/article/peerReview?id=10.1371/journal.pbio.3001124 |
| R19 | PLOS Comput Biol | 2024 | Benchmarking the negatives: Effect of negative data generation on the classification of miRNA-mRNA interactions | https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012385 |
| R20 | PLOS Comput Biol | 2025 | Benchmarking uncertainty quantification for protein engineering | https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012639 |
| R21 | PLOS Comput Biol | 2026 | Beyond profiles: Supervised repeat annotation using protein embeddings (TREAD) | https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1014994 |
| R22 | PLOS Comput Biol | 2024 | Prediction of virus-host associations using protein language models and multiple instance learning (EvoMIL) | https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012597 |
| R23 | PLOS Comput Biol | 2024 | A modular protein language modelling approach to immunogenicity prediction | https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012511 |
| R24 | Nature Communications | 2024 | PLMSearch: Protein language model powers accurate and fast sequence search for remote homology | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46808-5/MediaObjects/41467_2024_46808_MOESM2_ESM.pdf |
| R25 | Nature Communications | 2025 | DPFunc: accurately predicting protein function via deep learning with domain-guided structure information | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-54816-8/MediaObjects/41467_2024_54816_MOESM3_ESM.pdf |
| R26 | Nature Communications | 2024 | Improving prediction performance of general protein language model by domain-adaptive pretraining on DNA-binding protein (ESM-DBP) | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-52293-7/MediaObjects/41467_2024_52293_MOESM2_ESM.pdf |
| R27 | Nature Communications | 2024 | Data leakage inflates prediction performance in connectome-based machine learning models | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46150-w/MediaObjects/41467_2024_46150_MOESM2_ESM.pdf |
| R28 | Nature Communications | 2022 | Learning meaningful representations of protein sequences | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-022-29443-w/MediaObjects/41467_2022_29443_MOESM3_ESM.pdf |
| R29 | Nature Communications | 2024 | Genomic language model predicts protein co-regulation and function (gLM) | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46947-9/MediaObjects/41467_2024_46947_MOESM2_ESM.pdf |
| R30 | Nature Communications | 2025 | LassoESM a tailored language model for enhanced lasso peptide property prediction | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-63412-3/MediaObjects/41467_2025_63412_MOESM5_ESM.pdf |

Coverage: 30 reports in total.
- Protein language model (PLM) or embedding applications: 14 (R1–R3, R10, R14, R21–R26, R28–R30).
- Protein, sequence or function predictors: 9 (R4–R9, R12, R13, R17).
- Plant immunity and plant–pathogen computational or evolution studies: 4 (R11, R15, R16, R18).
- Benchmark or leakage-methodology papers: 3 (R19, R20, R27).

### 1b. Concrete criticisms per report

- **R1 GPSite.** Lack of significant new insight, because it reproduces analyses from the earlier literature. Comparisons with other tools are "slightly unconvincing" because training methods and data differ between tools. The eLife assessment notes "imperfections of the comparisons… from intrinsic differences between training methods and data."
- **R2 PLMGraph-Inter.**
  - The redundancy control is pair-level only. The reviewer asks for a stricter test in which *no* monomer of a test pair falls in a training MMseqs2 cluster, because one protein binds several partners and this causes residual leakage.
  - AlphaFold-Multimer (AFM) and the new model have different training-date cutoffs, so the comparison is unfair. The reviewer asks for evaluation on structures outside both training sets.
  - Gains in the "failed" bins rely on knowing the ground truth, so they are "not actionable in a real use-case."
- **R3 Squidly.** Limited by the biases of public databases. Predictions need biological context and experimental validation.
- **R4 ProteInfer.**
  - Build the validation set from GO experimental evidence codes.
  - Split GO results by aspect (MFO/BPO/CCO).
  - Add BLAST and Naive baselines to all analyses.
  - Clarify single model vs ensemble, and which one runs on the website.
  - Explain how the work differs from existing methods.
  - Report results separately for test sequences >70% and <70% identical to training.
  - Explain why the CNN has higher precision at low recall than BLAST.
  - Give guidance on when to use which tool.
- **R5 RaSP.**
  - Compare with existing methods, including "shallow" ML. Results may already sit at the noise ceiling of the data.
  - Rosetta was used as the gold standard; the reviewers question this.
  - Test on many more AlphaFold models and relate accuracy to model confidence.
  - Is the disease vs benign difference significant? There may be a systematic bias.
  - Test more thoroughly against experimental data and against other methods.
  - Check the antisymmetry condition.
  - Compare buried vs exposed sites.
  - Compare speed with other tools.
  - Keep the application secondary to the method.
  - The comparison with existing methods is "rather anecdotal."
  - The text overstates the utility of computational ddG predictions.
- **R6 PARROT.** Guide non-experts on validation and metrics (e.g. when ROC is appropriate). Output many test metrics by default. Warn users when the training set is unbalanced.
- **R7 TCR specificity.**
  - Performance on unseen peptides is near random.
  - Swapping positives and negatives across train and test splits inflates benchmark performance (IMMREP), so a leakage-free benchmark is needed.
  - The work is highly technical and hard to translate into practical use.
- **R8 PPIscreenML.**
  - The "non-interacting" set is not guaranteed to be non-interacting (non-cognate pairs instead). This explains the different pDockQ AUC.
  - Retrain on the pDockQ negative set.
  - Wrong pDockQ version (v1 instead of v2.1). Compare with ranking confidence, not only ipTM.
  - Other scores are missing and should be cited.
  - No ablation of ipTM's contribution.
  - Models are not in the GitHub repository and there is no licence.
  - A 1:1 class ratio is unrealistic given the true PPI prevalence.
  - The benchmark is dominated by stable complexes, so weak or transient interactions are untested.
  - Compare with simpler metrics on the realistic ligand–receptor task.
- **R9 PPI-hotspotID.**
  - The comparison with FTMap is invalid because the reference paper was misinterpreted (a different definition of hot spot).
  - Many earlier ML hot-spot methods exist, so the approach is not fundamentally novel.
  - Validation is incomplete.
- **R10 PLM and IDR motifs.**
  - The argument that ESM2 scores correlate with MSA conservation is circular, because PLMs already encode conservation.
  - Conservation is a poor surrogate for function in IDRs.
  - Needs orthogonal experimental or in-silico tests.
  - Without a family-level holdout (low-identity clustering) and prospective tests, memorisation of near-duplicates cannot be excluded.
  - Lack of theoretical grounding.
- **R11 MADA motif (NLR).**
  - Mechanism missing: how could a 29-aa peptide act alone, and what about oligomerisation or membrane association?
  - Include non-MADA N-termini as controls in the swap experiments ("Maybe MADA motif is not special?").
  - Direct evidence is lacking. Rx (1–17) has cell-death activity without MADA, which challenges the proposed sensor/helper classification.
  - Discuss the pitfalls explicitly.
- **R12 RBMs.**
  - Place the work accurately against prior frameworks (e.g. Hopfield-Potts) and compare with them.
  - Methods are deferred to "elsewhere", but they must be in the paper. The GitHub link was a placeholder.
  - Tested on only 4 proteins, so overfitting is a risk. Test prospectively (CAMEO) or on a large set with a single hyperparameter choice, against EVfold and CCMpred.
  - Analyse accuracy as a function of Neff.
  - Phylogenetic bias in the alignments affects generalisation.
- **R13 IDEA.**
  - Many competitors exist.
  - Interpretability is limited.
  - Depends on preserved interface geometry, so performance on novel folds is uncertain.
  - Gives different outputs for reverse-complement sequences.
  - The comparisons with existing methods were addressed in revision.
- **R14 MSA-Transformer generation.**
  - Do the hyperparameters generalise beyond one family?
  - Check bmDCA convergence and regularisation. The comparison is unfair: T=0 sampling vs T=1 sampling.
  - Is the AlphaFold-confidence difference statistically significant? Provide RMSD to the native structures.
  - Provide simpler sample-diversity metrics.
  - No experimental validation; a retrospective evaluation on published datasets is suggested instead.
- **R15 INR receptor evolution (plant LRR-RLP).**
  - Interpret the specificity residues on a predicted structure.
  - Explain the genomic events behind the independent losses.
  - Possible false positives in the ROS or ethylene assays.
  - Non-responsive homologs may still be functional receptors for unknown ligands.
  - Presence/absence across the pangenome is unknown.
  - Show P-values on the graphs.
  - RLPs are "dynamic" like NLRs, so the two conserved examples are not representative.
- **R16 Gall-forming secretome (plant effectors).**
  - Important conclusions are not verified by experiments.
  - Sequence alignments are used on sequence-unrelated proteins; use structure-based alignment (Foldseek).
  - Report pLDDT and PAE.
  - "Sequence-unrelated" claims need care.
- **R17 Inhibitory-receptor pipeline.** No direct experimental validation of the putative receptors. The rediscovery of known targets is the main evidence.
- **R18 RefPlantNLR.**
  - Add a benchmark of domain-architecture classification, which was the main motivation for NLRtracker.
  - Define "genuine NLR" and how false positives were determined (P-loop NTPases unrelated to NB-ARC).
  - Report the InterProScan and domain thresholds and any length cutoffs.
  - The dataset is biased towards a few species (mostly Arabidopsis).
  - Explain how "the 5 most popular" tools were chosen.
  - Users want an online database rather than flat files.
  - Test whether functionally validated NLRs differ from random NLRs.
  - Question whether NLRs defined only by autoimmunity should be included.
  - Gene-model annotation is a key error source and must be discussed.
  - No reuse licence on GitHub.
  - Similar tools exist (NLR-Annotator).
  - Only false negatives are benchmarked, not false positives.
  - Define domain-prediction accuracy.
  - Compare tools that work at different levels (loci vs proteins).
  - Use terminology consistently.
- **R19 Benchmarking negatives.**
  - Accuracy alone is insufficient.
  - Analyse bias across multiple negative sets and give guidelines for choosing negatives.
  - Only one model was tested (XGBoost).
  - Test shuffled-pair negatives.
  - Zenodo data are not split into train and test sets, which hurts reproducibility.
  - Random 80/20 splitting may leak information between similar sequences.
  - Undersampling is not explained.
  - Dataset nomenclature is ambiguous.
  - Explain how the literature search for negative-generation methods was done.
  - Filtering thresholds are arbitrary.
- **R20 Uncertainty-quantification benchmark.**
  - Too results-dense, so it needs curation.
  - Claims that one model beats another need statistical tests. Resample the training data, use several starting points for active learning and Bayesian optimisation, and report standard deviations across seeds.
  - Several metrics are redundant.
  - The representation and architecture are unclear.
  - Not a novel method, but valuable because the benchmark is thorough.
- **R21 TREAD (repeats, PLM embeddings).**
  - The code is hard to run: the README has no instructions, the tool needs precomputed embeddings, the web server has length limits and there is no CLI.
  - Limited innovation, since PLM embeddings are standard.
  - Comparison with Pfam/HMMER is questionable. It is supervised vs generative (positives-only) training, so the gain cannot be attributed to the embeddings.
  - Dedicated repeat tools exist.
  - Justify ProtT5 over more common PLMs.
  - Distinguish repeat detection from remote homology.
  - No comparison with Foldseek, DALI or TM-align.
  - Check whether the hits are functionally related.
- **R22 EvoMIL.**
  - No benchmark against existing virus-host tools.
  - Add BLASTp/BLASTn as a fundamental baseline. This was repeated in round 2: "important to examine the difficulty of the problem."
  - Robustness to incomplete metagenomic contigs is untested.
  - Limited to a fixed set of hosts, so an "Other" class is needed.
  - The negative-set strategy is questionable. Visualise pos/neg similarity, because sequence-similarity-based design is preferred.
  - The host-count cutoffs are stringent.
  - 49% multi-class accuracy might be matched by BLAST.
  - The UMAP claims are not supported; use quantitative clustering.
  - Use cross-validation folds and report standard deviations.
  - Beats the simple k-mer baseline in only 16 of 36 eukaryotes.
  - Architecture details are missing for reproducibility.
- **R23 Genesis immunogenicity.** Leakage control by 8-mer matching needs justifying; why not identity clustering? Analyse SHAP in relation to known contacts. No ablation on the number of layers. Compare with a general PLM backbone (ESM2) as feature extractor. Masking rate not reported.
- **R24 PLMSearch.**
  - The benchmark is selective and "deceptive". pLM-BLAST is missing, along with HHblits/HHpred, jackhmmer, MMseqs2 profile search, Foldseek and others, measured for both speed and sensitivity.
  - The tool is a wrapper around existing tools, so the innovation is unclear.
  - Speed and memory scaling are hidden in the supplement.
  - Reports no alignments.
  - Add threading baselines.
  - Report "first-hit accuracy" rather than TPs up to the first FP.
  - The TM-score normalisation is wrong.
  - Too many tests.
  - Only 5 Swiss-Prot test proteins, and they are redundant with training.
  - The random SCOPe40 8:2 split lets sequences up to 39% identical sit in both sets. Plot each test sequence's closest identity to the training set.
  - Swiss-Prot had no homology filtering; restrict to <30% identity.
  - Performance will drop for sequences without Pfam hits, so discuss it.
  - Compare with EAT.
  - Add a PfamClan-only ablation.
- **R25 DPFunc.**
  - Improvements are marginal, so use bootstrapping to test significance and robustness.
  - Is structure needed? What about low-pLDDT regions?
  - Explain the CC and BP-specific gains.
  - Add "negative controls" at similar sequence identity but with different functions.
  - Active-site claims need established benchmarks and comparison with SOTA ("might simply predict all histidines").
  - Explain what GO prediction can and cannot do.
  - Discuss moonlighting.
- **R26 ESM-DBP.**
  - The gain may come from more data and fine-tuning, not the method.
  - Justify the choice of MLP vs BiLSTM heads.
  - Include fine-tuning of all layers.
  - The comparison with CLAPE-DB uses a different training set, so compare on the same dataset and split.
  - Does saliency hold for low-homology sequences?
  - The number of fine-tuned blocks was chosen on test data (overfitting to the test set). Use validation only.
  - Report MCC.
  - Recheck the TP/FP colouring.
  - Do an error analysis.
- **R27 Data leakage (connectome).**
  - Generalise the lessons to other fields.
  - The metrics (r, R²) are insensitive to some leakage, so use MSE.
  - The family-leakage test is underpowered: restrict to multi-member families.
  - Does model capacity affect memorisation?
  - Share the code.
  - Discuss solutions and checklists.
  - Hyperparameter and dimensionality-reduction leakage were not covered.
  - Define the groups for grouped CV according to the deployment scenario.
- **R28 Protein representations.**
  - Pooling strategies are not comprehensive.
  - Details are missing (bottleneck AE, hyperparameters, base architecture).
  - Results differ from TAPE, possibly because of hyperparameters; tune each embedding fairly.
  - Validation performance is not reported.
  - The TAPE validation set is not homology-reduced, so the claim is too broad. Hold out identity clusters down to <30%.
  - t-SNE vs VAE comparison is not like-for-like; use quantitative separation measures.
  - Test whether embedding distance transfers Pfam/GO annotations better than BLAST.
- **R29 gLM.**
  - Missing related work.
  - The name "genomic LM" is misleading.
  - Compare with other genomic LMs.
  - Justify the PCA dimensionality.
  - Add a baseline with simple features (bag-of-words, length, counts), because otherwise the contribution of the PLM signal cannot be judged.
  - "Cluster distinctly" claims from UMAP are not substantiated; use silhouette scores.
  - Is the 2–3% gain within the standard error?
  - The random split must be split by sequence redundancy and genomic context to avoid leakage.
  - Concatenated embeddings double the parameters, which risks overfitting on an EC set reduced only at 70%.
  - Use embedding-based annotation transfer as a baseline.
  - Provide error estimates for all comparisons.
  - Prokaryote-only limitation.
- **R30 LassoESM.**
  - Redundancy-reduction details are missing, so "assessment of effectiveness is close to impossible due to leakage."
  - Bacterial-only scope.
  - Foundational prior work is missing.
  - Document the datasets, negative-sample generation and cross-attention design.
  - GitHub preprocessing is incomplete.
  - Distinguish clearly what the model was trained on from what it predicts, because pretraining saw the sequences it later predicts.
  - Explain the split construction.
  - Show the class composition.
  - Give examples and physical interpretation.

---

## Section 2. Recurring criticisms checklist (35 items)

Format: **pattern**, count /30, then the reports that raise it with up to 3 representative links.

### A. Novelty and positioning

1. **The contribution is incremental, or a wrapper around existing tools or embeddings, and the conceptual advance must be stated explicitly.** Count 9/30 (R1, R4, R9, R12, R18, R20, R21, R24, R26). Links: [R24](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46808-5/MediaObjects/41467_2024_46808_MOESM2_ESM.pdf), [R21](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1014994), [R9](https://elifesciences.org/articles/96643/peer-reviews)
2. **Missing or uncited prior work and competing tools.** Count 9/30 (R4, R8, R9, R12, R15, R22, R24, R29, R30). Links: [R24](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46808-5/MediaObjects/41467_2024_46808_MOESM2_ESM.pdf), [R22](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012597), [R30](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-63412-3/MediaObjects/41467_2025_63412_MOESM5_ESM.pdf)
3. **Practical utility and scope are unclear: what the tool can and cannot do, and whether gains are actionable for end users.** Count 8/30 (R2, R4, R8, R18, R22, R25, R27, R29). Links: [R2](https://elifesciences.org/articles/92184/peer-reviews), [R25](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-54816-8/MediaObjects/41467_2024_54816_MOESM3_ESM.pdf), [R4](https://elifesciences.org/articles/80942/peer-reviews)
4. **A benchmark or negative-result paper is acceptable without a new method if it is thorough, but it must give actionable guidelines.** Count 3/30 (R19, R20, R27). Links: [R20](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012639), [R19](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012385), [R27](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46150-w/MediaObjects/41467_2024_46150_MOESM2_ESM.pdf)

### B. Datasets and labels

5. **Ground-truth quality and the definition of positives are questioned.** Examples: experimental-evidence-only labels, Rosetta used as the gold standard, the meaning of "genuine NLR", database bias. Count 7/30 (R3, R4, R5, R18, R19, R22, R30). Links: [R4](https://elifesciences.org/articles/80942/peer-reviews), [R18](https://journals.plos.org/plosbiology/article/peerReview?id=10.1371/journal.pbio.3001124), [R5](https://elifesciences.org/articles/82593/peer-reviews)
6. **The negative set is not truly negative, is too easy, or is poorly documented.** Reviewers ask how negatives were generated and for pos/neg similarity to be shown. Count 7/30 (R7, R8, R18, R19, R22, R25, R30). Links: [R8](https://elifesciences.org/articles/98179/peer-reviews), [R22](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012597), [R19](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012385)
7. **Taxonomic or species bias and limited coverage of the training and benchmark data.** Examples: Arabidopsis-heavy data, few hosts, bacteria only. Count 5/30 (R3, R18, R22, R29, R30). Links: [R18](https://journals.plos.org/plosbiology/article/peerReview?id=10.1371/journal.pbio.3001124), [R22](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012597), [R30](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-63412-3/MediaObjects/41467_2025_63412_MOESM5_ESM.pdf)
8. **Class balance is unrealistic compared with real prevalence, or the handling of imbalance is unexplained.** Count 4/30 (R6, R8, R19, R22). Links: [R8](https://elifesciences.org/articles/98179/peer-reviews), [R6](https://elifesciences.org/articles/70576/peer-reviews), [R19](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012385)
9. **Dataset construction, curation, filtering thresholds and nomenclature are not documented well enough to reproduce.** Count 4/30 (R18, R19, R22, R30). Links: [R19](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012385), [R30](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-63412-3/MediaObjects/41467_2025_63412_MOESM5_ESM.pdf), [R18](https://journals.plos.org/plosbiology/article/peerReview?id=10.1371/journal.pbio.3001124)

### C. Splits and leakage

10. **Random splits or weak redundancy reduction leak homologs into the test set; reviewers demand identity-clustered or family-level holdouts, often at <30% identity.** Count 11/30 (R2, R4, R7, R10, R19, R23, R24, R27, R28, R29, R30). Links: [R24](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46808-5/MediaObjects/41467_2024_46808_MOESM2_ESM.pdf), [R28](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-022-29443-w/MediaObjects/41467_2022_29443_MOESM3_ESM.pdf), [R29](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46947-9/MediaObjects/41467_2024_46947_MOESM2_ESM.pdf)
11. **Stratify performance by similarity to the training set.** Examples: >70% vs <70% identity bins, a "closest training identity" histogram, behaviour on low-homology inputs. Count 4/30 (R4, R7, R24, R26). Links: [R4](https://elifesciences.org/articles/80942/peer-reviews), [R24](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46808-5/MediaObjects/41467_2024_46808_MOESM2_ESM.pdf), [R7](https://elifesciences.org/articles/93934/peer-reviews)
12. **Hyperparameter or model selection used the test set, or validation results are not reported; hyperparameters may not generalise.** Count 5/30 (R12, R14, R26, R27, R28). Links: [R26](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-52293-7/MediaObjects/41467_2024_52293_MOESM2_ESM.pdf), [R28](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-022-29443-w/MediaObjects/41467_2022_29443_MOESM3_ESM.pdf), [R14](https://elifesciences.org/articles/79854/peer-reviews)
13. **Test items overlap with pretraining data or a competitor's training data.** Examples: PLM pretraining saw the test sequences, different date cutoffs, Pfam overlap. Count 4/30 (R2, R10, R24, R30). Links: [R2](https://elifesciences.org/articles/92184/peer-reviews), [R30](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-63412-3/MediaObjects/41467_2025_63412_MOESM5_ESM.pdf), [R10](https://elifesciences.org/articles/105309/peer-reviews)
14. **Leakage through non-sequence dependencies.** Examples: shared partners, families or sites, genomic context. Groups must be defined for the intended deployment. Count 3/30 (R2, R27, R29). Links: [R27](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46150-w/MediaObjects/41467_2024_46150_MOESM2_ESM.pdf), [R2](https://elifesciences.org/articles/92184/peer-reviews), [R29](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46947-9/MediaObjects/41467_2024_46947_MOESM2_ESM.pdf)

### D. Baselines and fairness

15. **Simple or homology baselines are missing.** Examples: BLAST/BLASTp, a naive baseline, HMM/Pfam, k-mer or bag-of-words features, embedding nearest-neighbour transfer. Count 8/30 (R4, R5, R8, R21, R22, R24, R28, R29). Links: [R22](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012597), [R4](https://elifesciences.org/articles/80942/peer-reviews), [R29](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46947-9/MediaObjects/41467_2024_46947_MOESM2_ESM.pdf)
16. **State-of-the-art competitors are missing or chosen selectively.** Count 10/30 (R5, R8, R12, R13, R18, R21, R22, R24, R25, R29). Links: [R24](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46808-5/MediaObjects/41467_2024_46808_MOESM2_ESM.pdf), [R5](https://elifesciences.org/articles/82593/peer-reviews), [R21](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1014994)
17. **Comparisons are not like-for-like: different training data or splits, a supervised method compared with a positives-only HMM, unequal tuning or parameter budgets.** Count 7/30 (R1, R2, R14, R21, R26, R28, R29). Links: [R26](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-52293-7/MediaObjects/41467_2024_52293_MOESM2_ESM.pdf), [R21](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1014994), [R1](https://elifesciences.org/articles/93695/peer-reviews)
18. **A competitor is misconfigured, run at the wrong version, misinterpreted, or scored with an inappropriate normalisation, or reproduced numbers differ from the original paper.** Count 4/30 (R8, R9, R24, R28). Links: [R8](https://elifesciences.org/articles/98179/peer-reviews), [R9](https://elifesciences.org/articles/96643/peer-reviews), [R24](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46808-5/MediaObjects/41467_2024_46808_MOESM2_ESM.pdf)
19. **Ablations are needed to attribute gains**, e.g. which component, feature or score drives the performance, and whether results hold across model families. Count 7/30 (R8, R19, R21, R23, R24, R26, R29). Links: [R24](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46808-5/MediaObjects/41467_2024_46808_MOESM2_ESM.pdf), [R8](https://elifesciences.org/articles/98179/peer-reviews), [R19](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012385)

### E. Statistics

20. **No significance tests, error bars, bootstrap or seed variance; marginal gains may be noise.** Count 7/30 (R5, R14, R15, R20, R22, R25, R29). Links: [R25](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-54816-8/MediaObjects/41467_2024_54816_MOESM3_ESM.pdf), [R20](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012639), [R29](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46947-9/MediaObjects/41467_2024_46947_MOESM2_ESM.pdf)
21. **Metrics are inadequate or incomplete.** Reviewers name accuracy-only reporting, missing MCC, metrics that are blind to the error type, top-hit accuracy, per-category breakdown and undefined "accuracy". Count 8/30 (R4, R5, R6, R18, R19, R24, R26, R27). Links: [R27](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46150-w/MediaObjects/41467_2024_46150_MOESM2_ESM.pdf), [R19](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012385), [R18](https://journals.plos.org/plosbiology/article/peerReview?id=10.1371/journal.pbio.3001124)
22. **Qualitative UMAP or t-SNE claims ("clusters distinctly") need quantitative cluster metrics such as silhouette scores or within/between distances.** Count 3/30 (R22, R28, R29). Links: [R29](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46947-9/MediaObjects/41467_2024_46947_MOESM2_ESM.pdf), [R28](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-022-29443-w/MediaObjects/41467_2022_29443_MOESM3_ESM.pdf), [R22](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012597)
23. **Test sets or case studies are too small, or the analysis is underpowered.** Count 4/30 (R5, R12, R24, R27). Links: [R12](https://elifesciences.org/articles/39397/peer-reviews), [R24](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46808-5/MediaObjects/41467_2024_46808_MOESM2_ESM.pdf), [R27](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46150-w/MediaObjects/41467_2024_46150_MOESM2_ESM.pdf)

### F. Generalisation and external validation

24. **An independent, external, established or prospective benchmark is needed.** Count 6/30 (R5, R7, R10, R12, R14, R25). Links: [R12](https://elifesciences.org/articles/39397/peer-reviews), [R25](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-54816-8/MediaObjects/41467_2024_54816_MOESM3_ESM.pdf), [R7](https://elifesciences.org/articles/93934/peer-reviews)
25. **No experimental (wet-lab) validation of predictions.** Count 6/30 (R3, R10, R11, R14, R16, R17). Links: [R16](https://elifesciences.org/articles/105185/peer-reviews), [R17](https://elifesciences.org/articles/92870/peer-reviews), [R14](https://elifesciences.org/articles/79854/peer-reviews)
26. **Out-of-distribution performance is untested or poor.** Examples: unseen families or peptides, proteins without Pfam hits, novel folds, weak or transient cases. Count 5/30 (R7, R8, R13, R22, R24). Links: [R24](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46808-5/MediaObjects/41467_2024_46808_MOESM2_ESM.pdf), [R7](https://elifesciences.org/articles/93934/peer-reviews), [R13](https://elifesciences.org/articles/105565/peer-reviews)
27. **Realistic deployment conditions are not tested.** Examples: proteome or database-scale runs, input quality (gene models, incomplete contigs), whether the predictions are actionable. Count 6/30 (R2, R5, R8, R18, R22, R24). Links: [R18](https://journals.plos.org/plosbiology/article/peerReview?id=10.1371/journal.pbio.3001124), [R22](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012597), [R5](https://elifesciences.org/articles/82593/peer-reviews)

### G. Interpretability and biology

28. **Biological insight, mechanism, case studies or error analysis are missing**, e.g. why the model succeeds or fails, and negative-control cases. Count 9/30 (R1, R4, R10, R12, R15, R21, R25, R26, R30). Links: [R25](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-54816-8/MediaObjects/41467_2024_54816_MOESM3_ESM.pdf), [R26](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-52293-7/MediaObjects/41467_2024_52293_MOESM2_ESM.pdf), [R15](https://elifesciences.org/articles/81050/peer-reviews)
29. **Circularity: the model is "validated" against signal it already encodes** (PLM vs conservation, Pfam step vs Pfam-annotated test set, repeat match vs homology). Count 3/30 (R10, R21, R24). Links: [R10](https://elifesciences.org/articles/105309/peer-reviews), [R24](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46808-5/MediaObjects/41467_2024_46808_MOESM2_ESM.pdf), [R21](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1014994)
30. **Report confidence or uncertainty of predictions or of the inputs** (pLDDT/PAE, calibration, the competitor's own confidence score). Count 4/30 (R2, R16, R20, R25). Links: [R16](https://elifesciences.org/articles/105185/peer-reviews), [R2](https://elifesciences.org/articles/92184/peer-reviews), [R20](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012639)

### H. Reproducibility and code

31. **Code, models or data are unavailable, unusable or unlicensed.** This includes missing deposited train/test splits and README files without run instructions. Count 8/30 (R8, R12, R18, R19, R21, R22, R27, R30). Links: [R21](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1014994), [R8](https://elifesciences.org/articles/98179/peer-reviews), [R19](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012385)
32. **Methods are under-specified: architecture, hyperparameters, thresholds/cutoffs (e.g. InterProScan E-values, length filters), or which model variant was used.** Count 10/30 (R4, R5, R12, R18, R20, R22, R23, R28, R29, R30). Links: [R18](https://journals.plos.org/plosbiology/article/peerReview?id=10.1371/journal.pbio.3001124), [R28](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-022-29443-w/MediaObjects/41467_2022_29443_MOESM3_ESM.pdf), [R12](https://elifesciences.org/articles/39397/peer-reviews)
33. **Usability for non-experts:** a web server or database, user guidance, and runtime/memory scaling compared with competitors. Count 6/30 (R4, R5, R6, R18, R21, R24). Links: [R6](https://elifesciences.org/articles/70576/peer-reviews), [R24](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46808-5/MediaObjects/41467_2024_46808_MOESM2_ESM.pdf), [R18](https://journals.plos.org/plosbiology/article/peerReview?id=10.1371/journal.pbio.3001124)

### I. Writing and claims

34. **Overclaiming:** claims not supported by the evidence or broader than the experiment, a selective framing, or overstated utility. Count 7/30 (R5, R8, R10, R22, R24, R28, R29). Links: [R28](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-022-29443-w/MediaObjects/41467_2022_29443_MOESM3_ESM.pdf), [R5](https://elifesciences.org/articles/82593/peer-reviews), [R24](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-46808-5/MediaObjects/41467_2024_46808_MOESM2_ESM.pdf)
35. **Clarity:** results are too dense or the paper has too many tests, terminology is inconsistent or misleading (e.g. "annotation", "genomic LM", "SS-predictor"), limitations are not stated, or figures are hard to read. Count 10/30 (R3, R7, R8, R11, R18, R19, R20, R22, R24, R29). Links: [R20](https://journals.plos.org/ploscompbiol/article/peerReview?id=10.1371/journal.pcbi.1012639), [R18](https://journals.plos.org/plosbiology/article/peerReview?id=10.1371/journal.pbio.3001124), [R11](https://elifesciences.org/articles/49956/peer-reviews)

### Ranking (most frequent first)

| Rank | Pattern | Item | Count |
|------|---------|------|-------|
| 1 | Homology leakage from random or weakly reduced splits | #10 | 11 |
| 2 | Missing or selective SOTA comparisons | #16 | 10 |
| 2 | Under-specified methods and thresholds | #32 | 10 |
| 2 | Clarity, terminology and limitations | #35 | 10 |
| 5 | Incremental novelty | #1 | 9 |
| 5 | Missing prior work | #2 | 9 |
| 5 | Missing biological insight and error analysis | #28 | 9 |
| 8 | Missing simple/homology baselines (BLAST, Pfam, k-mer) | #15 | 8 |
| 8 | Inadequate metrics | #21 | 8 |
| 8 | Code and data availability | #31 | 8 |
| 8 | Unclear practical utility | #3 | 8 |

---

## Section 3. Implications for this manuscript

A re-evaluation of PRGminer-like R-protein predictors falls squarely in the "benchmark/negative-result" genre (R19, R20, R27). Reviewers accept such papers when the evaluation is thorough and ends in actionable guidance. Based on the patterns above, a referee for Frontiers in Plant Science would probably check the following.

1. **Leakage control is airtight and quantified (#10, #11, #13, #14).**
   - State the clustering tool, identity and coverage thresholds, and whether clustering is run on the full pooled set *before* splitting.
   - Show a histogram of each test protein's maximum identity to the training set, for both the original (published) split and the cluster-disjoint split.
   - Report performance stratified by identity bin (e.g. <30%, 30–50%, 50–70%, >70%).
   - Address leakage through paralogs and gene families shared across species, and whether whole families (e.g. one NLR clade) can be held out.
   - Acknowledge that ESM2 pretraining (UniRef50/90) has seen most test sequences. Say why this does not invalidate the comparison, because labels are not seen.
2. **Negatives are defensible and documented (#6, #8, #9).**
   - Explain why developmental RLKs (e.g. BRI1, CLV1, ERECTA-family proteins) are true non-R proteins. Reviewers will ask about dual-function receptors and RLKs with immune roles (BAK1/SERK, FLS2-like) that might be mislabelled.
   - Describe the length-matching procedure.
   - Show pos/neg similarity distributions.
   - Report results under realistic prevalence (proteome-scale base rates), not only balanced sets. Use precision and PPV at the operating point.
3. **Label provenance (#5, #7).**
   - Separate experimentally validated R genes (e.g. RefPlantNLR-type evidence) from homology-inferred "R-like" positives. Explain how class labels were obtained from PRGminer's source databases.
   - Quantify taxonomic bias (Arabidopsis, rice, wheat, tomato) and test transfer to held-out species or clades.
4. **Baselines are simple, strong and fair (#15–#19).**
   - BLASTp nearest-neighbour label transfer, Pfam/HMMER (NB-ARC, LRR, TIR, kinase) domain rules, and NLRtracker/NLR-Annotator-style pipelines should all run on *the same* splits.
   - Add a k-mer/composition baseline, ESM2 embedding nearest-neighbour transfer and a linear probe.
   - Run PRGminer exactly as distributed (version and thresholds stated), and retrain it on the new splits if possible. Reviewers penalise misconfigured or outdated competitors (R8, R9).
   - Include ablations that separate the contribution of the embedding from that of the classifier.
5. **Statistics (#20–#23).**
   - Report confidence intervals (bootstrap over proteins or clusters), several seeds or folds, and paired tests for the main comparisons.
   - Use MCC, AUPRC and per-class (NLR/RLK/RLP subclass) metrics, not accuracy alone.
   - Back any UMAP of ESM2 embeddings with silhouette or kNN-purity numbers.
6. **Hyperparameters and model selection (#12).** Choose them on validation folds within the training clusters only, and say so explicitly.
7. **Generalisation and deployment (#24–#27).**
   - Proteome-scale analysis: how many predicted R proteins per genome, compared with NLRtracker counts.
   - Sensitivity to gene-model quality (fragmented or partial NLRs).
   - Behaviour on proteins without Pfam hits.
   - An external, temporally later set (R genes cloned after the training data cutoff) if available.
8. **Biology and interpretation (#28–#30).**
   - Error analysis of false positives (kinases, P-loop NTPases, LRR proteins) and false negatives (atypical or integrated-domain NLRs, RLPs).
   - Avoid circular validation, e.g. claiming success on proteins that carry the same Pfam domains used to define the labels.
9. **Positioning (#1–#4).**
   - Frame the paper as a re-evaluation with concrete recommendations ("how to benchmark R-protein predictors"). Do not present it as a new tool.
   - Cite RefPlantNLR/NLRtracker, NLR-Annotator, DRAGO2/3, NLGenomeSweeper, PRGdb and the general homology-leakage literature.
10. **Reproducibility (#31–#33).** Deposit the exact cluster assignments, train/val/test IDs, negative lists, model weights and scripts with a licence. Record the versions of PRGminer, ESM2, BLAST, Pfam and HMMER.
11. **Claims (#34, #35).**
    - Avoid saying the tools "do not work". Quantify the performance drop and state the conditions under which it occurs.
    - Keep terms consistent (R protein vs NLR vs PRR, "hard negative", "cluster-disjoint").
    - Include an explicit limitations section.
