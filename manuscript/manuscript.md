# Plant resistance-protein predictors recognise receptor architecture, not immune function

Running title: R-protein predictors learn architecture

Authors: AUTHOR_1^1^, AUTHOR_2^1^ (placeholders; to be completed by the authors)

^1^ AFFILIATION_PLACEHOLDER

Correspondence: CORRESPONDING_AUTHOR_PLACEHOLDER (email placeholder)

Keywords: plant immunity; disease resistance genes; NLR; receptor-like kinase; machine learning; benchmark; protein language model; data leakage

## Abstract

Sequence-based predictors of plant disease-resistance (R) proteins report accuracies close to 100% and are offered for R-gene discovery in crops and their wild relatives, yet they are evaluated against negative sets of proteins that lack the domains typical of immune receptors. We asked what these predictors actually recognise. We built a benchmark from experimentally validated NLR immune receptors (RefPlantNLR) and plant receptors with experimental evidence for a role in defence, and contrasted them with three negative sets: generic plant proteins, generic proteins matched for length, and receptor kinases and receptor-like proteins with experimental evidence for developmental roles and no annotated immune function. We evaluated the released PRGminer model without retraining, and retrained representative predictors (dipeptide-composition CNN, k-spaced amino-acid-pair SVM, composition random forest), protein language model embeddings (ESM2), BLAST nearest-neighbour transfer and a rule that only checks domain architecture, under random and 30%-identity cluster-disjoint cross-validation with a locked test set. PRGminer called 67 of 68 developmental receptors R proteins (98.5%; 95% CI 92.1–99.7%), against 4.4% of generic proteins, and on the Arabidopsis proteome it called 705 of 729 receptor-architecture proteins. Every retrained learning method separated positives from generic proteins with an area under the ROC curve (AUROC) of at least 0.98 under cluster-disjoint evaluation; the architecture rule scored 1 by construction and protein length alone 0.96. Against developmental receptors of the same architecture as the immune positives, no method was better than chance (AUROC 0.28–0.53), and when trained directly on that contrast the best pooled AUROC was 0.67, which protein length alone also reached. Current predictors therefore identify receptor architecture and length, which annotation tools already provide, and do not identify immune function; candidate lists from them should be read as receptor inventories. The main limitation is the small number of receptors with experimental functional labels.

## Introduction

Plants detect pathogens with two families of immune receptors. Cell-surface pattern-recognition receptors, mostly receptor-like kinases (RLKs) and receptor-like proteins (RLPs), recognise conserved microbial molecules (Boutrot and Zipfel, 2017), as the flagellin receptor FLS2, the EF-Tu receptor EFR and the rice resistance protein Xa21 illustrate (Song et al., 1995; Gómez-Gómez and Boller, 2000; Zipfel et al., 2006). Intracellular nucleotide-binding leucine-rich repeat receptors (NLRs) recognise pathogen effectors, either directly or through integrated decoy domains (Cesari et al., 2014; Sarris et al., 2016), and the two layers potentiate each other (Jones and Dangl, 2006; Yuan et al., 2021). NLRs are the largest and most variable family of plant immune receptors (Monteiro and Nishimura, 2018; Contreras et al., 2023). Cloned resistance (R) genes from both families are the basis of much resistance breeding, and finding new ones in crops and wild relatives remains slow despite enrichment sequencing of NLR repertoires (Jupe et al., 2013; Witek et al., 2016; Brabham et al., 2025). Genome-wide NLR catalogues now cover hundreds of plant genomes (Martin et al., 2022; Li et al., 2023; Smith et al., 2025), which raises the question of which of these receptors are functional R proteins. Computational prioritisation of candidate R genes is therefore attractive, and several sequence-based machine-learning predictors have been published, including prPred (Wang et al., 2021a), prPred-DRLF (Wang et al., 2021b), a pairwise-energy stacking model (Chen et al., 2022), PlantDRPpred (Gahlot et al., 2024) and PRGminer (Duhan et al., 2025), the last two reporting accuracies or AUROCs between 0.95 and 0.99.

These numbers depend on what the predictors are asked to separate. Positive sets are dominated by NLRs and receptor kinases, which share recognisable domain architectures: NB-ARC with C-terminal leucine-rich repeats for NLRs (Kourelis et al., 2021), and an extracellular domain, a transmembrane helix and a kinase domain for RLKs (Tang et al., 2017). Negative sets are drawn from proteins without such domains. A model can then reach high accuracy by detecting architecture, which motif- and domain-based annotation tools such as NLR-Annotator (Steuernagel et al., 2020) and NLRtracker (Kourelis et al., 2021) already do without any learning. The same receptor architectures, however, are used for functions unrelated to immunity. The leucine-rich repeat RLKs BRI1, CLAVATA1 and the ERECTA family control brassinosteroid signalling, meristem size and organ growth (Li and Chory, 1997; Clark et al., 1997; Shpak, 2013), and the RLK family as a whole diversified across land plants into many developmental roles (Liu et al., 2017). A predictor that has learned immune function should separate such receptors from immune ones; a predictor that has learned architecture cannot.

Two further properties of the published evaluations could inflate performance. First, train and test proteins are usually separated at random or after removing only near-identical sequences, so close homologs are shared across the split; generic analyses of protein machine learning show that this inflates reported performance (Walsh et al., 2021; Kapoor and Narayanan, 2023; Joeres et al., 2025). Only PlantDRPpred evaluated at 40% identity (Gahlot et al., 2024), although full-length homology alone identifies NB-LRR genes well (Andolfo et al., 2022). Second, R proteins are long (median about 1,000 residues) while random plant proteins are short, so length and composition alone may separate the classes. In a full-text audit of 16 recent Frontiers in Plant Science articles that present sequence-based predictors (benchmark/rubric_scores.csv), none used identity-clustered splits as the evaluation unit and none used negatives that share domains with the positives.

Here we test these explanations directly. We assembled positives with experimental evidence of immune function, three negative tiers that remove the architecture and length shortcuts in turn, and a cluster-disjoint evaluation protocol with a locked test set and an external set of cloned R genes. We applied this benchmark to the released PRGminer model and to retrained representatives of the published approaches, to protein language model embeddings (Lin et al., 2023), and to homology and architecture baselines. We asked whether published-style predictors call developmental receptors R proteins (Figure 2), how estimates change under identity control and harder negatives (Figure 3, Table 3), whether simple baselines match learned predictors (Figure 3), whether any method separates immune from developmental receptors of the same architecture (Figure 5, Table 4), and what this implies when a predictor is run on a complete proteome (Figure 6).

## Materials and Methods

### Pre-registration and test-set lock

Hypotheses, datasets, splits, methods, metrics, statistical tests and the criteria for supporting or refuting each hypothesis were written into a pre-registration and committed to version control before any model was trained or evaluated (experiments/PREREGISTRATION.md in the code repository). Every later change is listed there with its date and reason and is summarised below (Deviations from the pre-registration). A locked test set and an external set were evaluated once, by a single logged release run after all development work had finished (results/test_access_log.csv records 2 accesses).

### Positive sets

Positives were proteins with experimental evidence of an immune function. The first source was RefPlantNLR v20200528, a curated set of 415 experimentally validated NLRs (Kourelis et al., 2021). The second source was UniProtKB/Swiss-Prot release 2026_04 (UniProt Consortium, 2024), from which we took plant (Viridiplantae) proteins that carry a receptor architecture (defined below) and an experimentally supported annotation (evidence code ECO:0000269 or its descendants) to "defense response to other organism" (GO:0098542) or a descendant term, retrieved through QuickGO (Binns et al., 2009). Exact duplicate sequences were kept once. Gene Ontology terms and their descendants were taken from the Gene Ontology knowledgebase as served by QuickGO on the download date (Gene Ontology Consortium, 2023).

### Negative tiers

Three negative tiers were defined before any modelling. Generic negatives (N_gen) were a fixed random sample of 10,000 Swiss-Prot plant proteins without receptor architecture and without any defence or immunity annotation at any evidence level. Length-matched negatives (N_gen_len) were drawn from N_gen so that their length distribution matched that of the positives decile by decile (one negative per positive). Developmental receptors (N_dev) were Swiss-Prot plant proteins with a receptor architecture, an experimentally supported annotation to "developmental process" (GO:0032502) or a descendant term, and no defence or immunity annotation at any evidence level. Table 1 gives the composition of each set.

### Domain architecture

Receptor architecture was assigned with hmmsearch (HMMER 3; Eddy, 2011) using the curated gathering thresholds of 23 Pfam 39.0 families (Paysan-Lafosse et al., 2024): NB-ARC, TIR, Rx-type coiled coil, RPW8, five leucine-rich repeat families, two kinase families, LysM, four lectin families, wall-associated kinase and malectin domains and the cysteine-rich DUF26 domain. A transmembrane segment was called when a 19-residue window outside the first 40 residues had a mean Kyte–Doolittle hydropathy of at least 1.6. Proteins with NB-ARC were classed as NLRs; proteins with a kinase domain, a transmembrane segment and an ectodomain as RLKs (LRR, LysM, lectin or other); proteins with an ectodomain and a transmembrane segment but no kinase as RLPs; and proteins with only TIR as TIR-only. The Pfam architecture rule used as a baseline scores 1 for any receptor architecture and 0 otherwise.

### Identity clusters, splits and external set

All benchmark sequences were clustered with MMseqs2 (Steinegger and Söding, 2017) at 30% identity and 50% coverage (sensitivity 7.5). The locked test set consisted of whole clusters drawn at random (seed 20261129) until about 20% of the proteins of each group were reached. The remaining development set was used in two protocols: stratified random 5-fold cross-validation, and stratified 5-fold cross-validation in which whole 30%-identity clusters were held out together (cluster-disjoint). Both were repeated with ten seeds (0–9). Developmental receptors were never used for training in the main experiment (E2); they were scored only when their cluster was in the test fold. As an external set we used PRGdb 4.0 reference R genes (Calle García et al., 2021), keeping the 64 with less than 90% identity to any benchmark protein.

### Predictors

The released PRGminer v0.2.0 Phase I model (Duhan et al., 2025; commit 15322bf) was run unchanged with its own dipeptide-composition encoding and decision threshold of 0.5. Retrained predictors were: a re-implementation of the PRGminer architecture read from its released model graph (two 1-D convolutions with 128 and 256 filters, dense layers of 512 and 256 units; DPC-CNN); k-spaced amino-acid-pair composition (k = 0–5; Chen et al., 2007) with an RBF support-vector machine, as in prPred; amino-acid and dipeptide composition with a random forest (500 trees); mean-pooled embeddings from the ESM2 protein language models with 8 and 35 million parameters (Lin et al., 2023) with L2-regularised logistic regression (sequences longer than 1,022 residues were embedded in windows and averaged); BLAST nearest-neighbour transfer (blastp, e-value 10; score = best bitscore to a training positive minus best bitscore to a training negative; Altschul et al., 1997); the Pfam architecture rule; and logistic regression on log length. Each learned method had the same budget of eight hyperparameter configurations, chosen once per protocol by inner 3-fold cross-validation of the same split type on the development data and then fixed for all seeds and folds (Supplementary Table S1). Class weights were balanced in all learned methods.

### Immune versus developmental receptors

To test whether any method can separate immune from developmental receptors that share an architecture when trained on that contrast (E3), we took the non-NLR receptor proteins of the development set (28 immune, 57 developmental, 15 clusters at 30% identity) and ran cluster-disjoint 5-fold cross-validation with ten seeds for each method, with the same tuning budget.

### Proteome-scale analysis

All Arabidopsis thaliana proteins of reference proteome UP000006548 (longest isoform per gene, 28,880 genes) were annotated with the same architecture rules and scored with the released PRGminer model.

### Metrics and statistics

The primary metrics were the fraction of proteins that PRGminer called R in each set, with Wilson 95% intervals (Wilson, 1927) and a Fisher exact test between developmental receptors and generic proteins, and for retrained methods the AUROC of positives against each negative tier separately. We report the mean and standard deviation over ten seeds together with the area under the precision–recall curve, which is more informative under class imbalance (Saito and Rehmsmeier, 2015), and a 95% interval from 2,000 bootstrap resamples of 30%-identity clusters on seed-averaged out-of-fold scores, because proteins in a cluster are not independent. Paired differences between methods were assessed on the same resamples, and differences between protocols with Wilcoxon signed-rank tests over seeds; Holm's procedure (Holm, 1979) corrected each family of comparisons. Pre-registered decision rules: H1 was supported if PRGminer called at least half of the developmental receptors R and at least 30 percentage points more than generic proteins; H2 if composition-based models lost at least 0.10 AUROC from generic negatives under random splits to developmental receptors under cluster-disjoint splits; H3 if the architecture rule or BLAST came within 0.02 AUROC of the best composition model against generic negatives under cluster-disjoint splits.

### Deviations from the pre-registration

Four changes were made before the results they affect were seen, and one analysis was added afterwards. (i) The locked-test draw was changed from 20% of clusters to about 20% of proteins per group, because large developmental-receptor clusters had put 39 of 68 developmental receptors into the locked set. (ii) Hyperparameters were tuned once per method and protocol rather than inside every outer fold, with eight instead of 20 configurations, for compute reasons; this affects all methods equally. (iii) The release protocol and the external metric (sensitivity at the threshold giving 95% specificity on locked generic negatives) were specified before the release run. (iv) The retrained DPC-CNN, whose 50.6 million parameters cost about three minutes per epoch on our hardware, was run with one fixed configuration, at most ten epochs and seed 0 only. (v) After seeing the development results we added, as an exploratory analysis, the AUROC of non-NLR immune receptors against developmental receptors from the E2 out-of-fold scores, because the pre-registered positives-versus-developmental AUROC mixes NLR-versus-RLK architecture with immune-versus-developmental function.

### Software and hardware

Analyses used Python 3.13 with scikit-learn (Pedregosa et al., 2011), PyTorch (Paszke et al., 2019), Hugging Face transformers, HMMER 3, MMseqs2 and BLAST+, on 4 CPU cores with 15 GB RAM and no GPU. A single command (run_all.py) reproduces every result, table and figure; a quick mode exercises every code path in minutes.

## Results

### The released PRGminer model calls developmental receptors R proteins

To begin, we asked whether a published predictor distinguishes immune from developmental receptors. PRGminer called 99.5% of the 401 immune positives R proteins (95% CI 98.2–99.9%), which is expected because many of them are probably in its training data. It also called 67 of 68 developmental receptors R proteins (99%; 95% CI 92.1–99.7%), compared with 4.4% of generic proteins (95% CI 4.0–4.8%; Fisher exact p <0.001) and 2.8% of length-matched generic proteins (Figure 2, Table 2). Pre-registered hypothesis H1 was therefore supported. The developmental receptors called R include the brassinosteroid receptor BRI1, CLAVATA1 and members of the ERECTA family, whose loss-of-function phenotypes are developmental. On the external PRGdb set, PRGminer called 38 of 64 cloned R genes R (59%). The answer to the first question is that PRGminer treats receptor architecture as sufficient evidence of an R protein.

### Generic negatives make the task solvable by architecture and length

We next asked how retrained predictors behave as the negatives become harder and the split stricter. Against generic negatives, every learning method other than the length-only model reached an AUROC of at least 0.984 under cluster-disjoint cross-validation (Figure 3A, Table 3). The Pfam architecture rule, which uses no training data, scored 1.000 because generic negatives are defined by the absence of receptor domains; this is a property of the task as published, not a merit of the rule. Log length alone reached 0.961. Matching negatives for length removed the length signal (length-only AUROC 0.530) but left the learned methods above 0.97 (Figure 3B), so architecture is enough. BLAST nearest-neighbour transfer (0.995) and the architecture rule were within 0.02 AUROC of the best composition model, supporting H3.

Against developmental receptors, estimates depended on the protocol and on the features (Figure 3C). The prPred-style k-spaced-pair SVM fell from 0.665 under random splits to 0.520 under cluster-disjoint splits (Wilcoxon over seeds, Holm-adjusted p 0.012), and the composition random forest from 0.913 to 0.846. Both lost more than 0.10 AUROC relative to their performance against generic negatives under random splits, supporting H2. The ESM2 embeddings kept an AUROC near 0.94 against developmental receptors under both protocols.

That stability did not reflect immune function. Most positives are NLRs, whose NB-ARC architecture differs from the receptor kinases and receptor-like proteins that make up the developmental set. Restricting the positives to the 29 non-NLR immune receptors, so that both classes share architecture, every method fell to or below chance under cluster-disjoint evaluation (Figure 3D; exploratory analysis): ESM2-8M 0.512, ESM2-35M 0.532, BLAST 0.496, random forest 0.330, SVM 0.347. Values below 0.5 mean that developmental receptors received higher R scores than immune receptors of the same architecture. Models trained against generic proteins therefore separate receptor architectures, not immune from non-immune receptors.

### Immune and developmental receptors of the same architecture are not separable with current data

We then asked whether training directly on the immune-versus-developmental contrast helps (E3). With cluster-disjoint evaluation on development data, pooled AUROCs were 0.505 (95% cluster-bootstrap CI 0.235–0.606) for ESM2-8M, 0.493 (0.357–0.661) for the SVM and 0.324 (0.219–0.513) for the random forest (Figure 5, Table 4). Three methods reached about two-thirds: protein length (0.672, 0.431–0.853), ESM2-35M (0.666, 0.466–0.765) and BLAST nearest neighbours (0.664, 0.566–0.836). With 15 identity clusters the intervals are wide, and only the BLAST interval excluded 0.5. The locked test subset contained 6 immune and 11 developmental receptors in 5 clusters. There, ESM2-35M (0.909, 0.676–1.000) and BLAST (0.803, 0.712–0.955) ranked immune receptors higher, ESM2-8M did not (0.439, 0.357–0.833), and the other intervals spanned most of the possible range (Supplementary Table S3). We read these locked-test values as descriptive, as pre-registered. The answer is that, with the receptors that have experimental functional labels today, sequence features give at most weak separation of immune from developmental receptors of the same architecture, of a size that protein length alone also reaches; whether the larger language model carries a real functional signal cannot be decided with this many labelled receptors.

### Consequences at proteome scale

Finally, we asked what PRGminer's behaviour means when it is applied to a whole proteome. Of 28,880 Arabidopsis genes, PRGminer called 1,855 R proteins (Figure 6). It called 705 of the 729 proteins with any receptor architecture, including every protein classed as an LRR-RLK (100%) or lectin RLK (100%) and 94% of NLRs. It also called 4.1% of the proteins without receptor architecture; because these are the large majority of the proteome, they made up 62% of all calls. A candidate list produced this way therefore consists of the receptor inventory of the genome plus a larger number of non-receptor proteins, and its content of true R genes is set by the base rates of these classes, not by the accuracy reported on a balanced benchmark.

### Locked test set and external set

The release run reproduced the development conclusions (Table 5). On locked-test proteins, AUROC against generic negatives was at least 0.938 for every learned method, and against developmental receptors it ranged from 0.726 to 0.943. At the threshold giving 95% specificity on locked generic negatives, sensitivity on the external PRGdb R genes ranged from 22% to 61%.

## Discussion

Our main finding is that the published approach to plant R-protein prediction, and every alternative we tried, recognises receptor architecture and, to a lesser extent, protein length, but not immune function. The released PRGminer model called 99% of developmental receptors R proteins. Retrained composition models lost most of their apparent ability to reject developmental receptors once close homologs were removed from the training folds. Against developmental receptors that share their architecture, immune receptors were not separable by any method beyond chance. The reported accuracies of 95% to 99% (Wang et al., 2021a; Gahlot et al., 2024; Duhan et al., 2025) are therefore accurate answers to an easier question than the one users ask.

The mechanism is visible in the benchmark design. Positive sets consist of NLRs and receptor kinases; negative sets consist of proteins without those domains. Domain architecture separates them perfectly, and composition features capture architecture indirectly because NB-ARC, leucine-rich repeats and kinase domains have characteristic residue and dipeptide frequencies. Length adds a second shortcut: in our data, log length alone reached an AUROC of 0.96 against generic proteins. The same pattern has been described for other protein predictors, where negative sampling and homology leakage let models learn dataset properties instead of biology (Kapoor and Narayanan, 2023; Joeres et al., 2025; Rafailidis et al., 2026), and it is an instance of shortcut learning in the general sense (Geirhos et al., 2020). Predictors that are evaluated with homology-partitioned data, such as DeepLoc 2.0 for subcellular localisation (Thumuluri et al., 2022), show that such protocols are practical. The plant case is more acute because the architecture of immune receptors is itself shared with large developmental receptor families (Liu et al., 2017; Shpak, 2013).

The ESM2 results deserve care. Protein language model embeddings were the only features whose performance against developmental receptors did not drop under cluster-disjoint evaluation, which at first suggests that they capture something beyond homology. The decomposition showed otherwise: their stability came from separating NLR positives from RLK negatives, a distinction that NB-ARC detection makes without learning. This is consistent with the view that unsupervised protein embeddings encode family and structural similarity (Lin et al., 2023), and it shows why evaluations need negatives that match the positives in architecture before any claim about function is made.

The results do not show that immune and developmental receptors are indistinguishable in principle. Function is determined by ligand-binding surfaces, co-receptor interactions and expression context, and only 28 immune and 57 developmental non-NLR receptors in the development data have experimental labels that meet our criteria. The weak BLAST signal (AUROC 0.66 on development data, 0.803 on the small locked subset) suggests that close homologs of known immune receptors are more often immune, which is the basis of current homology-guided discovery and is expected from the expansion of receptor families. ESM2-35M reached a similar development AUROC and a higher value on the locked subset, but its development interval included 0.5 and protein length alone reached the same development value, so we do not interpret it as evidence of a functional signal. A larger set of functionally characterised receptors, structure-based features of the ectodomain, or expression data could change the conclusion, and our benchmark provides the protocol to test that.

For users the implication is practical. When a sequence predictor is used to shortlist candidate R genes, its output should be treated as an inventory of NLR and receptor architectures, which annotation tools such as NLRtracker and NLR-Annotator produce more transparently (Steuernagel et al., 2020; Kourelis et al., 2021). Prioritisation among receptors needs other evidence, for example expression in response to infection (Brabham et al., 2025). For developers, we recommend three checks before reporting accuracy: identity-clustered splits at or below 30%, negatives matched for architecture and length, and a domain-rule and BLAST baseline in every comparison.

This study has limitations. First, experimental labels are scarce and biased: immune and developmental annotations come largely from Arabidopsis and a few crops, absence of an immune annotation does not prove that a receptor has no immune role, and some receptors such as BAK1 act in both processes (we excluded proteins with any defence annotation from the developmental set, which removes such dual-function receptors). Second, the E3 analysis rests on 15 identity clusters, so its intervals are wide and the locked-test estimate is descriptive only. Third, PRGminer's training data are not public, so we could not remove its training proteins from our positives; this can only inflate its sensitivity and does not affect its calls on developmental receptors unless these were in its negative set. Fourth, the retrained DPC-CNN was run with one configuration and one seed because of its compute cost. Fifth, the ESM2 models were pretrained on UniRef sequences that include most benchmark proteins, without functional labels. Sixth, the analysis of matched architectures was added after the development results were seen and is labelled exploratory.

Future work follows from these limits, and each would also enlarge the 15 identity clusters that bound our estimates today: larger sets of receptors with experimentally established functions, including dual-function receptors as a separate class; features derived from predicted ectodomain structures and ligand-binding residues; and evaluation of predictors on complete pan-NLRomes with experimentally tested candidates. We release the benchmark, splits, code and the decision rules so that new predictors can be tested against architecture-matched negatives before they are applied to discovery.

## Conclusion

Near-perfect accuracy of plant R-protein predictors reflects the detection of immune-receptor architecture and length. Under identity-controlled evaluation with developmental receptors as negatives, neither the released PRGminer model nor retrained composition, homology or protein language model predictors identify immune function. Predicted R genes from such tools should be treated as receptor inventories, and new predictors should be benchmarked against architecture-matched negatives.

## Data Availability Statement

All data are public. Code, benchmark protein lists and sequences, split files, results, tables and figures are available at REPOSITORY_URL_PLACEHOLDER and will be archived at Zenodo (DOI_PLACEHOLDER) on acceptance. Source data: UniProtKB/Swiss-Prot release 2026_04, QuickGO experimental annotations (downloaded 29 November 2026), RefPlantNLR v20200528 (Zenodo 10.5281/zenodo.3936022), PRGdb 4.0 reference R genes, Pfam 39.0, and PRGminer v0.2.0 (GitHub usubioinfo/PRGminer, commit 15322bf).

## Ethics Statement

This study used only publicly available protein sequences and annotations; no human participants, animals or new plant material were involved, and no ethics approval was required.

## Author Contributions

AUTHOR_1: Conceptualization, Methodology, Software, Formal analysis, Writing – original draft. AUTHOR_2: Validation, Writing – review and editing, Supervision. (CRediT placeholders; to be confirmed by the authors.)

## Funding

FUNDING_PLACEHOLDER (or: The authors declare that no financial support was received for the research and publication of this article.)

## Acknowledgments

Generative AI statement: the study design, code, analyses and draft text of this manuscript were produced with the assistance of Claude (Anthropic; model Claude Opus 5.5, accessed through Claude Code in November 2026). The authors reviewed, verified and take full responsibility for all content, including every number, citation and conclusion. The AI tool is not an author. Prompts and full logs are available in the code repository.

## Conflict of Interest

The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest.

## References

Altschul S (1997). Gapped BLAST and PSI-BLAST: a new generation of protein database search programs. *Nucleic Acids Research* 25, 3389-3402. doi: 10.1093/nar/25.17.3389

Andolfo G, Dohm JC, Himmelbauer H (2022). Prediction of NB‐LRR resistance genes based on full‐length sequence homology. *Plant Journal* 110, 1592-1602. doi: 10.1111/tpj.15756

Binns D, Dimmer E, Huntley R, Barrell D, O'Donovan C, Apweiler R (2009). QuickGO: a web-based tool for Gene Ontology searching. *Bioinformatics* 25, 3045-3046. doi: 10.1093/bioinformatics/btp536

Boutrot F, Zipfel C (2017). Function, Discovery, and Exploitation of Plant Pattern Recognition Receptors for Broad-Spectrum Disease Resistance. *Annual Review of Phytopathology* 55, 257-286. doi: 10.1146/annurev-phyto-080614-120106

Brabham HJ, Hernández-Pinzón I, Yanagihara C, Ishikawa N, Komori T, Matny ON, et al. (2025). Discovery of functional NLRs using expression level, high-throughput transformation and large-scale phenotyping. *Nature Plants* 11, 2100-2114. doi: 10.1038/s41477-025-02110-w

Calle García J, Guadagno A, Paytuvi-Gallart A, Saera-Vila A, Amoroso CG, D’Esposito D, et al. (2021). PRGdb 4.0: an updated database dedicated to genes involved in plant disease resistance process. *Nucleic Acids Research* 50, D1483-D1490. doi: 10.1093/nar/gkab1087

Cesari S, Bernoux M, Moncuquet P, Kroj T, Dodds PN (2014). A novel conserved mechanism for plant NLR protein pairs: the â€œintegrated decoyâ€ hypothesis. *Frontiers in Plant Science* 5. doi: 10.3389/fpls.2014.00606

Chen K, Kurgan LA, Ruan J (2007). Prediction of flexible/rigid regions from protein sequences using k-spaced amino acid pairs. *BMC Structural Biology* 7, 25. doi: 10.1186/1472-6807-7-25

Chen Y, Li Z, Li Z (2022). Prediction of Plant Resistance Proteins Based on Pairwise Energy Content and Stacking Framework. *Frontiers in Plant Science* 13, 912599. doi: 10.3389/fpls.2022.912599

Clark SE, Williams RW, Meyerowitz EM (1997). CLAVATA1Gene Encodes a Putative Receptor Kinase That Controls Shoot and Floral Meristem Size in Arabidopsis. *Cell* 89, 575-585. doi: 10.1016/S0092-8674(00)80239-1

Contreras MP, Lüdke D, Pai H, Toghani A, Kamoun S (2023). NLR receptors in plant immunity: making sense of the alphabet soup. *EMBO Reports* 24, EMBR202357495. doi: 10.15252/embr.202357495

Duhan N, Kaundal R (2025). PRGminer: harnessing deep learning for the prediction of resistance genes involved in plant defense mechanisms. *Frontiers in Plant Science* 16, 1411525. doi: 10.3389/fpls.2025.1411525

Eddy SR (2011). Accelerated Profile HMM Searches. *PLoS Computational Biology* 7, e1002195. doi: 10.1371/journal.pcbi.1002195

Gahlot PS, Choudhury S, Bajiya N, Kumar N, Raghava GPS (2024). Prediction of Plant Resistance Proteins Using Alignment‐Based and Alignment‐Free Approaches. *PROTEOMICS* 25, e202400261. doi: 10.1002/pmic.202400261

Geirhos R, Jacobsen JH, Michaelis C, Zemel R, Brendel W, Bethge M, et al. (2020). Shortcut learning in deep neural networks. *Nature Machine Intelligence* 2, 665-673. doi: 10.1038/s42256-020-00257-z

Gene Ontology Consortium, Aleksander SA, Balhoff J, Carbon S, Cherry JM, Drabkin HJ, et al. (2023). Gene Ontology knowledgebase in 2023. *GENETICS* 224, iyad031. doi: 10.1093/genetics/iyad031

Gómez-Gómez L, Boller T (2000). FLS2. *Molecular Cell* 5, 1003-1011. doi: 10.1016/S1097-2765(00)80265-8

Holm S. (1979) A simple sequentially rejective multiple test procedure. Scandinavian Journal of Statistics 6(2):65-70. https://www.jstor.org/stable/4615733

Joeres R, Blumenthal DB, Kalinina OV (2025). Data splitting to avoid information leakage with DataSAIL. *Nature Communications* 16, 3337. doi: 10.1038/s41467-025-58606-8

Jones JDG, Dangl JL (2006). plant immune system. *Nature* 444, 323-329. doi: 10.1038/nature05286

Jupe F, Witek K, Verweij W, Śliwka J, Pritchard L, Etherington GJ, et al. (2013). Resistance gene enrichment sequencing (RenSeq) enables reannotation of the NB‐LRR gene family from sequenced plant genomes and rapid mapping of resistance loci in segregating populations. *Plant Journal* 76, 530-544. doi: 10.1111/tpj.12307

Kapoor S, Narayanan A (2023). Leakage and the reproducibility crisis in machine-learning-based science. *Patterns* 4, 100804. doi: 10.1016/j.patter.2023.100804

Kourelis J, Sakai T, Adachi H, Kamoun S (2021). RefPlantNLR is a comprehensive collection of experimentally validated plant disease resistance proteins from the NLR family. *PLOS Biology* 19, e3001124. doi: 10.1371/journal.pbio.3001124

Li J, Chory J (1997). A Putative Leucine-Rich Repeat Receptor Kinase Involved in Brassinosteroid Signal Transduction. *Cell* 90, 929-938. doi: 10.1016/S0092-8674(00)80357-8

Li X, Ma L, Wang Y, Ye C, Guo C, Li Y, et al. (2023). PlantNLRatlas: a comprehensive dataset of full- and partial-length NLR resistance genes across 100 chromosome-level plant genomes. *Frontiers in Plant Science* 14, 1178069. doi: 10.3389/fpls.2023.1178069

Lin Z, Akin H, Rao R, Hie B, Zhu Z, Lu W, et al. (2023). Evolutionary-scale prediction of atomic-level protein structure with a language model. *Science* 379, 1123-1130. doi: 10.1126/science.ade2574

Liu PL, Du L, Huang Y, Gao SM, Yu M (2017). Origin and diversification of leucine-rich repeat receptor-like protein kinase (LRR-RLK) genes in plants. *BMC Evolutionary Biology* 17, 47. doi: 10.1186/s12862-017-0891-5

Martin EC, Ion CF, Ifrimescu F, Spiridon L, Bakker J, Goverse A, et al. (2022). NLRscape: an atlas of plant NLR proteins. *Nucleic Acids Research* 51, D1470-D1482. doi: 10.1093/nar/gkac1014

Monteiro F, Nishimura MT (2018). Structural, Functional, and Genomic Diversity of Plant NLR Proteins: An Evolved Resource for Rational Engineering of Plant Immunity. *Annual Review of Phytopathology* 56, 243-267. doi: 10.1146/annurev-phyto-080417-045817

Paszke A, Gross S, Massa F, Lerer A, Bradbury J, Chanan G, et al. (2019). PyTorch: An Imperative Style, High-Performance Deep Learning Library. *arXiv*. doi: 10.48550/arXiv.1912.01703

Paysan-Lafosse T, Andreeva A, Blum M, Chuguransky SR, Grego T, Pinto BL, et al. (2024). Pfam protein families database: embracing AI/ML. *Nucleic Acids Research* 53, D523-D534. doi: 10.1093/nar/gkae997

Pedregosa F, Varoquaux G, Gramfort A, Michel V, Thirion B, Grisel O, et al. (2011). Scikit-learn: machine learning in Python. *Journal of Machine Learning Research* 12, 2825-2830. https://jmlr.org/papers/v12/pedregosa11a.html

Rafailidis N, Hallee L, Peleg T, Horger C, Haviland L, Gleghorn JP (2026). Protify: A Benchmarking Platform Revealing Task Dependence and Homology Leakage in Protein Language Model Evaluation. **. doi: 10.64898/2026.11.04.764373

Saito T, Rehmsmeier M (2015). Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets. *PLOS ONE* 10, e0118432. doi: 10.1371/journal.pone.0118432

Sarris PF, Cevik V, Dagdas G, Jones JDG, Krasileva KV (2016). Comparative analysis of plant immune receptor architectures uncovers host proteins likely targeted by pathogens. *BMC Biology* 14, 8. doi: 10.1186/s12915-016-0228-7

Shpak ED (2013). Diverse Roles of ERECTA Family Genes in Plant Development. *Journal of Integrative Plant Biology* 55, 1238-1250. doi: 10.1111/jipb.12108

Smith M, Jones JT, Hein I (2025). Resistify: A Novel NLR Classifier That Reveals Helitron-Associated NLR Expansion in Solanaceae. *Bioinformatics and Biology Insights* 19, 11779322241308944. doi: 10.1177/11779322241308944

Song WY, Wang GL, Chen LL, Kim HS, Pi LY, Holsten T, et al. (1995). A Receptor Kinase-Like Protein Encoded by the Rice Disease Resistance Gene,
                    Xa21. *Science* 270, 1804-1806. doi: 10.1126/science.270.5243.1804

Steinegger M, Söding J (2017). MMseqs2 enables sensitive protein sequence searching for the analysis of massive data sets. *Nature Biotechnology* 35, 1026-1028. doi: 10.1038/nbt.3988

Steuernagel B, Witek K, Krattinger SG, Ramirez-Gonzalez RH, Schoonbeek Hj, Yu G, et al. (2020). NLR-Annotator Tool Enables Annotation of the Intracellular Immune Receptor Repertoire. *Plant Physiology* 183, 468-482. doi: 10.1104/pp.19.01273

Tang D, Wang G, Zhou JM (2017). Receptor Kinases in Plant-Pathogen Interactions: More Than Pattern Recognition. *Plant Cell* 29, 618-637. doi: 10.1105/tpc.16.00891

Thumuluri V, Almagro Armenteros JJ, Johansen AR, Nielsen H, Winther O (2022). DeepLoc 2.0: multi-label subcellular localization prediction using protein language models. *Nucleic Acids Research* 50, W228-W234. doi: 10.1093/nar/gkac278

UniProt Consortium, Bateman A, Martin MJ, Orchard S, Magrane M, Adesina A, et al. (2024). UniProt: the Universal Protein Knowledgebase in 2025. *Nucleic Acids Research* 53, D609-D617. doi: 10.1093/nar/gkae1010

Walsh I, Fishman D, Garcia-Gasulla D, Titma T, Pollastri G, ELIXIR Machine Learning Focus Group, et al. (2021). DOME: recommendations for supervised machine learning validation in biology. *Nature Methods* 18, 1122-1127. doi: 10.1038/s41592-021-01205-4

Wang Y, Wang P, Guo Y, Huang S, Chen Y, Xu L (2021a). prPred: A Predictor to Identify Plant Resistance Proteins by Incorporating k-Spaced Amino Acid (Group) Pairs. *Frontiers in Bioengineering and Biotechnology* 8, 645520. doi: 10.3389/fbioe.2020.645520

Wang Y, Xu L, Zou Q, Lin C (2021b). prPred‐DRLF: Plant R protein predictor using deep representation learning features. *PROTEOMICS* 22, 2100161. doi: 10.1002/pmic.202100161

Wilson EB (1927). Probable Inference, the Law of Succession, and Statistical Inference. *Journal of the American Statistical Association* 22, 209-212. doi: 10.1080/01621459.1927.10502953

Witek K, Jupe F, Witek AI, Baker D, Clark MD, Jones JDG (2016). Accelerated cloning of a potato late blight–resistance gene using RenSeq and SMRT sequencing. *Nature Biotechnology* 34, 656-660. doi: 10.1038/nbt.3540

Yuan M, Jiang Z, Bi G, Nomura K, Liu M, Wang Y, et al. (2021). Pattern-recognition receptors are required for NLR-mediated plant immunity. *Nature* 592, 105-109. doi: 10.1038/s41586-021-03316-6

Zipfel C, Kunze G, Chinchilla D, Caniard A, Jones JDG, Boller T, et al. (2006). Perception of the Bacterial PAMP EF-Tu by the Receptor EFR Restricts Agrobacterium-Mediated Transformation. *Cell* 125, 749-760. doi: 10.1016/j.cell.2006.03.037

## Figure legends

**Figure 1.** Study design. Positives (experimentally validated NLRs and plant receptors with experimental immune annotation) are contrasted with three negative tiers that remove, in turn, the domain-architecture and length differences between classes. Predictors are evaluated under random and 30%-identity cluster-disjoint cross-validation (ten seeds) on development data, and once on a locked test set, an external set of PRGdb reference R genes and the Arabidopsis proteome.

**Figure 2.** Fraction of proteins called R proteins by the released PRGminer model (default threshold) in each benchmark set, pooled over development and locked-test partitions. Bars show proportions; error bars are 95% Wilson intervals; numbers above bars give called/total. Developmental receptors: 67/68.

**Figure 3.** AUROC of retrained predictors under random (blue) and 30%-identity cluster-disjoint (orange) cross-validation on development data. (A) Positives versus generic proteins. (B) Positives versus length-matched generic proteins. (C) Positives versus developmental receptors. (D) Non-NLR immune receptors versus developmental receptors (exploratory, architecture-matched). Bars are means over ten seeds and error bars standard deviations (DPC-CNN*: one seed). The dotted line marks chance (0.5). The Pfam rule is untrained.

**Figure 4.** Length distributions (log10 residues) of immune positives, developmental receptors and generic proteins. The length difference between positives and generic proteins is a shortcut that length-matched negatives remove.

**Figure 5.** Immune versus developmental receptors of non-NLR architecture when predictors are trained on this contrast (development data; 28 immune, 57 developmental receptors in 15 identity clusters). Points are pooled out-of-fold AUROCs over ten seeds of cluster-disjoint cross-validation; error bars are 95% intervals from 2,000 bootstrap resamples of identity clusters. The dotted line marks chance.

**Figure 6.** Released PRGminer applied to the Arabidopsis thaliana proteome (28,880 genes, longest isoform). (A) Fraction of proteins called R in each architecture class, with called/total. (B) Number of R calls per class; proteins without receptor architecture make up 62% of all calls.

## Tables

**Table 1.** Benchmark composition: number of proteins, median length, number of 30%-identity clusters, number in the locked test set, and receptor-architecture classes per set (tables/table1_benchmark.csv).

**Table 2.** Released PRGminer calls by set and partition with 95% Wilson intervals, including the external PRGdb set (tables/table2_prgminer.csv).

**Table 3.** Development AUROCs (mean ± SD over ten seeds) of all predictors by protocol and negative tier, including the exploratory architecture-matched comparison (tables/table3_e2.csv).

**Table 4.** Immune versus developmental receptors trained on that contrast: seed mean ± SD, pooled AUROC and 95% cluster-bootstrap interval (tables/table4_e3.csv).

**Table 5.** Locked-test AUROCs by negative tier and external PRGdb sensitivity at 95% specificity on locked generic proteins for each retrained predictor (tables/table5_release.csv).
