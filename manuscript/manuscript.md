# Resistance-protein predictors flag developmental receptor kinases as plant immune receptors

Running title: R-protein predictors and receptor architecture

Authors: AUTHOR_1^1^, AUTHOR_2^1^ (placeholders; to be completed by the authors)

^1^ AFFILIATION_PLACEHOLDER

Correspondence: CORRESPONDING_AUTHOR_PLACEHOLDER (email placeholder)

Keywords: plant immunity; disease resistance genes; NLR; receptor-like kinase; machine learning; benchmark; protein language model; data leakage

Target journal and section: Frontiers in Plant Science, Plant Bioinformatics (Original Research).

## Abstract

Sequence-based predictors of plant disease-resistance (R) proteins report accuracies near 100% and are offered for R-gene discovery, but they are trained and tested against proteins that lack the domains of immune receptors. We tested what such predictors recognise, using receptors with experimental functional evidence. Immune positives were experimentally validated NLRs and plant receptors with experimental evidence for a role in defence; negatives were generic plant proteins, length-matched generic proteins, and receptor kinases and receptor-like proteins with experimental evidence for developmental roles only; receptors with both kinds of evidence were analysed separately. We ran the released PRGminer model without retraining and evaluated retrained composition, homology and protein-language-model (ESM2) predictors under cross-validation that held out whole 30%-identity sequence clusters, with nested tuning, label-permutation nulls and an external set of newly curated resistance proteins. PRGminer called 68 of 69 developmental receptors resistance proteins (98.6%; 95% CI 92.2–99.7%), including the brassinosteroid receptor BRI1 and the meristem receptor CLAVATA1, against 4.4% of generic proteins; on the Arabidopsis proteome it called 705 of 729 receptor-architecture proteins. Against generic proteins, domain architecture alone gave an area under the ROC curve (AUROC) of 0.99 and protein length alone 0.95; learned predictors added little. Within leucine-rich-repeat receptors, where immune (26) and developmental (59) proteins share architecture, no method separated the two reliably: the highest value (BLAST homology transfer, 0.84) rested on a single sequence cluster and fell to 0.61 when it was removed, and the learned features did not clear their permutation null after correction for multiple testing. On new R genes (<40% identity) homology recovered none while the architecture-sensitive embeddings recovered most (96%), so architecture detection generalises but immune-versus-developmental discrimination does not. Predictions from these tools are therefore receptor inventories: they flag receptor and kinase architecture, which annotation tools already provide, not demonstrated immune function. The main limitation is the small number of receptors with experimental functional labels.

## Introduction

Plants detect pathogens with two families of immune receptors. Cell-surface pattern-recognition receptors, mostly receptor-like kinases (RLKs) and receptor-like proteins (RLPs), recognise conserved microbial molecules (Boutrot and Zipfel, 2017), as the flagellin receptor FLS2, the EF-Tu receptor EFR and the rice resistance protein Xa21 illustrate (Song et al., 1995; Gómez-Gómez and Boller, 2000; Zipfel et al., 2006). Intracellular nucleotide-binding leucine-rich repeat receptors (NLRs) recognise pathogen effectors, either directly or through integrated decoy domains (Cesari et al., 2014; Sarris et al., 2016), and the two layers potentiate each other (Jones and Dangl, 2006; Yuan et al., 2021). NLRs are the largest and most variable family of plant immune receptors (Monteiro and Nishimura, 2018; Contreras et al., 2023). Cloned resistance (R) genes from both families are the basis of much resistance breeding, and finding new ones in crops and wild relatives remains slow despite enrichment sequencing of NLR repertoires (Jupe et al., 2013; Witek et al., 2016; Brabham et al., 2025). Genome-wide NLR catalogues now cover hundreds of plant genomes (Martin et al., 2022; Li et al., 2023; Smith et al., 2025), which raises the question of which of these receptors are functional R proteins. Computational prioritisation of candidate R genes is therefore attractive, and several sequence-based machine-learning predictors have been published, including prPred (Wang et al., 2021a), prPred-DRLF (Wang et al., 2021b), a pairwise-energy stacking model (Chen et al., 2022), PlantDRPpred (Gahlot et al., 2024) and PRGminer (Duhan and Kaundal, 2025), the last two reporting accuracies or AUROCs between 0.95 and 0.99.

These numbers depend on what the predictors are asked to separate. Positive sets are dominated by NLRs and receptor kinases, which share recognisable domain architectures: NB-ARC with C-terminal leucine-rich repeats for NLRs (Kourelis et al., 2021), and an extracellular domain, a transmembrane helix and a kinase domain for RLKs (Tang et al., 2017). Negative sets are drawn from proteins without such domains. A model can then reach high accuracy by detecting architecture, which motif- and domain-based annotation tools such as NLR-Annotator (Steuernagel et al., 2020) and NLRtracker (Kourelis et al., 2021) already do without any learning. The same receptor architectures, however, are used for functions unrelated to immunity. The leucine-rich repeat RLKs BRI1, CLAVATA1 and the ERECTA family control brassinosteroid signalling, meristem size and organ growth (Li and Chory, 1997; Clark et al., 1997; Shpak, 2013), and the RLK family as a whole diversified across land plants into many developmental roles (Liu et al., 2017). A predictor that has learned immune function should separate such receptors from immune ones; a predictor that has learned architecture cannot.

Two further properties of the published evaluations could inflate performance. First, train and test proteins are usually separated at random or after removing only near-identical sequences, so close homologs are shared across the split; generic analyses of protein machine learning show that this inflates reported performance (Walsh et al., 2021; Kapoor and Narayanan, 2023; Joeres et al., 2025). Only PlantDRPpred evaluated at 40% identity (Gahlot et al., 2024), although full-length homology alone identifies NB-LRR genes well (Andolfo et al., 2022). Second, R proteins are long (median about 1,000 residues) while random plant proteins are short (Figure 4), so length and composition alone may separate the classes. In a full-text audit of 16 recent Frontiers in Plant Science articles that present sequence-based predictors (Supplementary Table S4), none used identity-clustered splits as the evaluation unit and none used negatives that share domains with the positives.

Here we test these explanations directly (Figure 1). We assembled positives with experimental evidence of immune function, three negative tiers that remove the architecture and length shortcuts in turn, a separate class of receptors with both immune and developmental evidence, and a cluster-disjoint evaluation protocol with an external set of newly curated cloned R genes. We applied this benchmark to the released PRGminer model and to retrained representatives of the published approaches, to protein language model embeddings (Lin et al., 2023), and to homology and architecture baselines. We asked whether published-style predictors call developmental receptors R proteins (Figure 2), how estimates change under identity control and harder negatives (Figure 3, Table 3), whether simple baselines match learned predictors (Figure 3), whether any method separates immune from developmental receptors of the same architecture and what effect size the available labels can detect (Figure 5, Table 4), and what this implies when a predictor is run on a complete proteome (Figure 6).

## Materials and Methods

### Pre-registration and test-set lock

Hypotheses, datasets, splits, methods, metrics, statistical tests and the criteria for supporting or refuting each hypothesis were written into a pre-registration and committed to version control before any model was trained or evaluated (experiments/PREREGISTRATION.md in the code repository). After an independent review of a first version of this study, the protein labels, the analysis of tier AUROCs and the test for an immune-versus-developmental signal were revised; every change is dated in the pre-registration with its reason, was fixed before the revised results were seen, and is summarised below (Revisions). An external set was evaluated once, by a single logged access after all development runs had finished.

### Positive sets

Positives were proteins with experimental evidence of an immune function. The first source was RefPlantNLR v20200528, a curated set of 415 experimentally validated NLRs (Kourelis et al., 2021). The second source was UniProtKB/Swiss-Prot release 2026_04 (UniProt Consortium, 2024), from which we took plant (Viridiplantae) proteins that carry a receptor architecture (defined below) and an experimentally supported annotation to "defense response" (GO:0006952) or a descendant term, retrieved through QuickGO (Binns et al., 2009). We used the experimental evidence codes but excluded annotations qualified with NOT and those supported only by expression pattern (IEP), both of which had introduced errors in the first version of this study. Gene Ontology terms and their descendants were taken from the Gene Ontology knowledgebase as served by QuickGO on the download date (Gene Ontology Consortium, 2023). Exact duplicate sequences were kept once, with positives taking precedence over negatives.

### Negative tiers

Three negative tiers were defined before any modelling. Generic negatives (N_gen) were a fixed random sample of 9,567 Swiss-Prot plant proteins without receptor architecture and without any defence or immunity annotation at any evidence level. Length-matched negatives (N_gen_len) were drawn from N_gen so that their length distribution matched that of the positives decile by decile, exactly one negative per positive. Developmental receptors (N_dev) were Swiss-Prot plant proteins with a receptor architecture, an experimentally supported annotation to "developmental process" (GO:0032502) or a descendant term, and no defence or immunity annotation at any evidence level. Receptors with both an experimental immune and an experimental developmental annotation formed a separate dual-function class (D_dual, 17 proteins) that was never used for training and is reported separately. Table 1 gives the composition of each set.

### Domain architecture

Receptor architecture was assigned from the union of the UniProt Pfam cross-references and an hmmsearch (HMMER 3; Eddy, 2011) scan, using the curated gathering thresholds of 23 Pfam 39.0 families (Paysan-Lafosse et al., 2024): NB-ARC, TIR, Rx-type coiled coil, RPW8, five leucine-rich repeat families, two kinase families, LysM, four lectin families, wall-associated kinase and malectin domains and the cysteine-rich DUF26 domain. A transmembrane segment was taken from the UniProt curated keyword where present, otherwise called when a 19-residue window outside the first 40 residues had a mean Kyte–Doolittle hydropathy of at least 1.6. Proteins with NB-ARC were classed as NLRs, and all RefPlantNLR entries as NLRs; proteins with a kinase domain, a transmembrane segment and an ectodomain as RLKs (LRR, LysM, lectin or other); proteins with an ectodomain and a transmembrane segment but no kinase as RLPs; proteins with only TIR as TIR-only; and proteins with a kinase domain but no ectodomain or transmembrane segment as cytoplasmic kinases (used only in the proteome analysis). The Pfam architecture rule used as a baseline scores 1 for any receptor architecture (NLR, RLK, RLP or TIR-only) and 0 otherwise.

### Identity clusters, splits and external set

All benchmark sequences were clustered with MMseqs2 (Steinegger and Söding, 2017) at 30% identity and 50% coverage (sensitivity 7.5). Evaluation used two protocols: stratified random 5-fold cross-validation, and stratified 5-fold cross-validation in which whole 30%-identity clusters were held out together (cluster-disjoint), each repeated with ten seeds (0–9). Only positives and generic negatives were used for training; developmental and dual-function receptors were scored only when their cluster was in a test fold, never trained on. Holding out whole 30%-identity clusters reduces but does not remove cross-fold similarity, because MMseqs2 groups by a representative over partial coverage: in the seed-0 folds every positive still has some cross-fold training hit at 30% local identity and about half at 50%. The cluster-disjoint protocol is therefore a strong but imperfect homology control, which is why we report random cross-validation alongside it as an upper bound and interpret the homology-based result (BLAST, below) accordingly. The first version of this study also set aside a locked test partition and pre-registered a rule that an immune-versus-developmental signal would be declared present if the best model's 95% confidence interval on that partition excluded 0.5. Re-clustering the corrected protein set placed most developmental receptors in the locked partition, leaving too few for development, so the revised study uses cluster-disjoint cross-validation over all labelled proteins as the primary analysis. The first-version locked-test values are reported as history (Supplementary Table S3); two methods met the pre-registered rule there, but on only five clusters, which is why the revised analysis replaces that rule with a within-architecture permutation test and a cluster-stability check. The untouched external set was the reference proteins added in PRGdb 5.0 (Dublino et al., 2026b) that were absent from PRGdb 4.0 (Calle García et al., 2022), keeping the 23 with less than 40% identity to any benchmark protein (primary) and the 85 with less than 90% identity (sensitivity), identity taken from coverage-free best hits.

### Predictors

The released PRGminer v0.2.0 Phase I model (Duhan and Kaundal, 2025; commit 15322bf) was run unchanged with its own dipeptide-composition encoding and decision threshold of 0.5. Retrained predictors were: k-spaced amino-acid-pair composition (k = 0–5; Chen et al., 2007) with an RBF support-vector machine, as in prPred; amino-acid and dipeptide composition with a random forest (500 trees); mean-pooled embeddings from the ESM2 protein language models with 8 and 35 million parameters (Lin et al., 2023) with L2-regularised logistic regression (sequences longer than 1,022 residues were embedded in windows and averaged); BLAST nearest-neighbour transfer (blastp, e-value 10; score = best bitscore to a training positive minus best bitscore to a training negative; Altschul et al., 1997); the Pfam architecture rule; and logistic regression on log length. A re-implementation of the PRGminer convolutional architecture was evaluated in the first version of this study; because it did not reproduce the released model's graph (batch normalisation, pooling and residue encoding differ), the revised study relies on the released model itself and drops the re-implementation. Each learned method with a hyperparameter grid (four configurations) was tuned by nested inner 3-fold cross-validation of the same split type inside every outer training fold; BLAST, the Pfam rule and the length model are untuned (Supplementary Table S1). Class weights were balanced in all learned methods.

### Immune versus developmental receptors

To test whether any method can separate immune from developmental receptors that share an architecture when trained on that contrast (E3), we took the leucine-rich-repeat receptors (LRR-RLK and LRR-RLP, the classes with members on both sides; 26 immune, 59 developmental, 11 clusters at 30% identity) and ran cluster-disjoint and random 5-fold cross-validation with ten seeds and nested tuning. Because the immune fraction differs between the two subclasses, we built a null by permuting the immune and developmental labels within each subclass and refitting the model (2,000 permutations for BLAST, the two ESM2 embeddings and length; 200 for the random forest and SVM, which sit far inside their nulls at any resolution; pre-registration amendment A7); we report the observed AUROC against this null, the permutation p-value with a Holm correction across the six methods, and the 95th percentile of the null as the smallest AUROC the labels can distinguish from chance (the minimum detectable effect).

### Proteome-scale analysis

All Arabidopsis thaliana proteins of reference proteome UP000006548 (longest isoform per gene, 28,880 genes) were annotated with the same architecture rules and scored with the released PRGminer model.

### Metrics and statistics

The primary metrics were the fraction of proteins that PRGminer called R in each set, with Wilson 95% intervals (Wilson, 1927) and a Fisher exact test between developmental receptors and generic proteins, and for retrained methods the AUROC of positives against each negative tier. Because the negative tiers are not present in every fold, each tier AUROC was computed within each outer fold that contained both classes and averaged with weights equal to the number of tier proteins in the fold; the first version pooled out-of-fold scores across fold models, which are not on a common scale. Uncertainty came from a paired cluster bootstrap (2,000 resamples of 30%-identity clusters; resamples lacking a class were counted), and the number of clusters is reported for every tier; seed standard deviations describe optimisation variability only. Paired differences between methods and between protocols were taken from the same resamples, with Holm's procedure (Holm, 1979) correcting each family. Pre-registered decision rules: H1 was supported if PRGminer called at least half of the developmental receptors R and at least 30 percentage points more than generic proteins; H2 if composition models lost at least 0.10 AUROC from generic negatives under random splits to developmental receptors under cluster-disjoint splits; H3 if the architecture rule or BLAST came within 0.02 AUROC of the best composition model against generic negatives under cluster-disjoint splits.

### Revisions after review

Independent review of a first version prompted the following changes, each dated in the pre-registration and fixed before the revised results were seen. (i) Labels: NOT-qualified and expression-only (IEP) annotations are excluded; the immune term is the broader GO:0006952; receptors with both immune and developmental evidence form the separate dual-function class; architecture uses UniProt Pfam cross-references and curated transmembrane keywords in addition to the hmmsearch scan. These corrected specific errors, including a zygotic-arrest kinase and a stomatal-development receptor that had been mislabelled immune, and recovered immune receptors such as XA21 that the narrower term had missed. (ii) Tier AUROCs are computed within folds rather than from pooled out-of-fold scores. (iii) The immune-versus-developmental test is restricted to one architecture (LRR receptors), given a permutation null and a minimum detectable effect, and run under both protocols. (iv) Tuning is nested inside outer folds. (v) The retrained convolutional network is dropped. (vi) With no usable locked partition after re-clustering, all estimates come from cluster-disjoint cross-validation and the external set is the newly added PRGdb 5.0 references.

### Software and hardware

Analyses used Python 3.13 with scikit-learn (Pedregosa et al., 2011), PyTorch (Paszke et al., 2019), Hugging Face transformers, HMMER 3, MMseqs2 and BLAST+, on 4 CPU cores with 15 GB RAM and no GPU. A single command (run_all.py) reproduces every result, table and figure; a quick mode exercises every code path in minutes. Generative AI (Claude, Anthropic, accessed through Claude Code; see the Acknowledgments for versions) was used to help write the analysis code and draft text; all code was executed and all outputs were checked by the authors, and every number in this manuscript is read by a script from a machine-generated results file.

## Results

### The released PRGminer model calls developmental receptors R proteins

To begin, we asked whether a published predictor distinguishes immune from developmental receptors. PRGminer called 99.4% of the 471 immune positives R proteins (95% CI 98.1–99.8%), which is expected because many of them are probably in its training data. It also called 68 of 69 developmental receptors R proteins (98.6%; 95% CI 92.2–99.7%; 10 of 11 30%-identity clusters called entirely R), compared with 4.4% of generic proteins (95% CI 4.0–4.8%; Fisher exact p <0.001) and 3.4% of length-matched generic proteins (Figure 2, Table 2). Pre-registered hypothesis H1 was therefore supported. The developmental receptors called R include the brassinosteroid receptor BRI1 and the meristem receptor CLAVATA1, whose loss-of-function phenotypes are developmental, and all 17 of 17 dual-function receptors were also called R. On the external set of PRGdb 5.0 reference R genes with less than 40% identity to any benchmark protein, PRGminer called 18 of 23 R (78%). The released model therefore treats receptor architecture as sufficient evidence of an R protein, which matches its design: its own class scheme (Phase II) labels NLRs, several receptor-kinase families and receptor-like proteins as resistance-gene classes. The concern is not that the model malfunctions but that its "R gene" label denotes receptor architecture, which a reader is likely to take as demonstrated resistance function.

### Generic negatives make the task solvable by architecture and length

We next asked how retrained predictors behave as the negatives become harder and the split stricter. Against generic negatives, the architecture rule reached an AUROC of 0.994 with no training, because generic negatives are defined by the absence of receptor domains; this is a property of the task as published, not a merit of the rule. Log length alone reached 0.953, and the learned methods reached at least 0.99 (Figure 3A, Table 3). Matching negatives for length removed the length signal (length-only AUROC 0.509) but left the learned methods above 0.96 (Figure 3B), so architecture is enough on its own. BLAST nearest-neighbour transfer (0.994) and the architecture rule were within 0.02 AUROC of the best composition model, supporting H3.

Against developmental receptors the learned methods scored lower, by amounts that depended on the features (Figure 3C, Table 3). The composition random forest reached 0.822 and the prPred-style SVM 0.585 under cluster-disjoint evaluation, while the ESM2 embeddings stayed near 0.91 and BLAST near 0.95. Dual-function receptors behaved like developmental ones (Table 3). These AUROCs mix two differences at once, however, because most positives are NLRs whereas the developmental receptors are receptor kinases and receptor-like proteins, so a method is rewarded for telling NLR architecture from RLK architecture. We therefore did not treat the drop from generic to developmental negatives as evidence about immune function, and tested that question directly within one architecture (next section). Pre-registered hypothesis H2, framed around a composition model losing 0.10 AUROC from generic negatives under random splits to developmental receptors under cluster-disjoint splits, was met by the random forest and the SVM (Table 3), but we note that it confounds the negative set with the split and read it only as describing the generic-to-receptor gap, not a homology effect.

### Immune and developmental receptors of the same architecture cannot be separated with current labels

We then tested the immune-versus-developmental question within one architecture, training each method directly on the 26 immune and 59 developmental leucine-rich-repeat receptors (11 clusters at 30% identity) (Figure 5, Table 4). Because the immune fraction differs between LRR-RLKs and LRR-RLPs, a method that only tells those subclasses apart already scores above 0.5: permuting the labels within subclass and refitting (2,000 permutations on the seed-0 split for BLAST, ESM2 and length; 200 for the random forest and SVM; amendment A7) gave method-specific nulls with means from 0.42 (length) to 0.68 (ESM2-8M) and 95th percentiles of 0.73–0.79 across methods, the smallest AUROC these labels can distinguish from chance. BLAST nearest-neighbour transfer gave the highest observed value, 0.845, the only method to reach its null's upper tail (permutation p 0.000). This value is not stable. One 30%-identity cluster of related receptors holds 48 of the 26+59 proteins; when that cluster is removed from training and evaluation the BLAST AUROC falls to 0.609, and across the retrained leave-one-cluster-out jackknife it ranges from 0.61 to 0.89, so the significance is carried by that single cluster. Of the learned methods only ESM2-35M reached its null's upper tail: its seed-0 AUROC (0.794) was just above the null's 95th percentile (0.790, permutation p 0.042), but this did not survive Holm correction across the six methods (p 0.21) and the ten-seed mean (0.779) fell back inside the null; ESM2-8M (0.762), the random forest (0.671) and length (0.270) stayed inside their nulls at every seed. No method, including homology, separates immune from developmental receptors of the same architecture robustly with these labels: the one nominal signal rests on a single cluster of related proteins and is an upper bound on homology transfer, not a learned signal. Whether a usable signal exists is undecided with this many labelled receptors, which a recent larger-scale model argues it does (Dublino et al., 2026a) and which motivates testing with more data.

### Consequences at proteome scale

Finally, we asked what PRGminer's behaviour means when it is applied to a whole proteome. Of 28,880 Arabidopsis genes, PRGminer called 1,855 R proteins (Figure 6). It called 705 of the 729 proteins with receptor architecture (NLR, RLK or RLP), including 100% of LRR-RLKs and 94% of NLRs. A further 476 of its calls were cytoplasmic kinases, which share the kinase domain and include immune signalling kinases, so they are consistent with the tool's label scheme rather than clear errors. The remaining 674 calls (36% of the total) fell on proteins with neither receptor nor kinase architecture, that is 2.4% of such proteins; because these are the large majority of the proteome, even a low rate produces many calls. A candidate list produced this way therefore consists of the receptor and kinase inventory of the genome plus a tail of other proteins, and its content of true R genes is set by the base rates of these classes, not by the accuracy reported on a balanced benchmark.

### Generalisation to distant R genes

The within-architecture homology signal came from relatives of known immune receptors, so we asked whether it transfers to genuinely new R genes. On the 23 PRGdb 5.0 reference R genes added since version 4.0 and sharing less than 40% identity with any benchmark protein, evaluated once, the methods split sharply (Table 5). The architecture-sensitive predictors recovered most of them at the threshold giving 95% specificity on held-out generic proteins: ESM2-35M 96%, ESM2-8M 91%, and the released PRGminer model called 78% R. The homology baseline recovered none (0%; 23 genes), because by construction these sequences have no close benchmark homolog, and protein length recovered 30%. This is the mirror image of the within-architecture result and completes the picture: architecture detection generalises to new R genes but cannot tell immune from developmental receptors, whereas homology tells immune from developmental receptors among known-like sequences but recovers nothing new. No evaluated method provides immune-function discrimination that generalises to the distant candidates that discovery targets.

## Discussion

Our main finding is that published-style plant R-protein predictors, and the released PRGminer model, flag receptor and kinase architecture rather than demonstrated immune function. PRGminer called 98.6% of developmental receptors R proteins, including BRI1 and CLAVATA1, and all dual-function receptors. Composition models, homology transfer and protein language model embeddings all separated R proteins from generic proteins almost perfectly, which the architecture rule did with no training and protein length largely did on its own. These are accurate answers to an easier question than the one users ask, which is whether a receptor functions in immunity. Within one architecture, the only feature that told immune from developmental receptors apart was homology to known immune receptors (BLAST, AUROC 0.84); the composition and language-model predictors did not clear the subclass-permutation null after multiple-testing correction (ESM2-35M exceeded it only nominally, at a single seed; Holm-corrected p 0.21), so they add nothing beyond architecture and homology. Whether a learned signal beyond homology exists is undecided, because the labelled receptors are too few to detect an AUROC below about 0.79.

The mechanism is visible in the benchmark design. Positive sets consist of NLRs and receptor kinases; negative sets consist of proteins without those domains. Domain architecture separates them, and composition features capture architecture indirectly because NB-ARC, leucine-rich repeats and kinase domains have characteristic residue and dipeptide frequencies. Length adds a second shortcut: log length alone reached an AUROC of 0.95 against generic proteins. The same pattern has been described for other protein predictors, where negative sampling and homology leakage let models learn dataset properties instead of biology (Kapoor and Narayanan, 2023; Joeres et al., 2025; Rafailidis et al., 2026), and it is an instance of shortcut learning in the general sense (Geirhos et al., 2020). Homology-partitioned evaluation, as in DeepLoc 2.0 for subcellular localisation (Thumuluri et al., 2022), shows that stricter protocols are practical. The plant case is acute because the architecture of immune receptors is shared with large developmental receptor families (Liu et al., 2017; Shpak, 2013), so the idea that a predicted gene set is a list of resistance-gene analogues rather than confirmed R genes (Sekhwal et al., 2015), as implemented in homology pipelines such as RGAugury (Li et al., 2016), applies directly.

Within one architecture, no feature separated immune from developmental receptors robustly. The highest value came from homology (BLAST, 0.84), but it rested on one dominant sequence cluster and collapsed to 0.61 without it, and the learned predictors did not clear a within-subclass permutation null after multiple-testing correction. The external set shows the same thing from the other side: on R genes with less than 40% identity to the benchmark, homology recovered none while the architecture-sensitive embeddings recovered most. The two tasks dissociate. Detecting R-versus-generic rests on architecture, which the embeddings and the released model capture and which generalises to new sequences; telling immune from developmental receptors of the same architecture rests on homology to known immune receptors, which does not generalise. Current discovery exploits the second, finding candidates as relatives of cloned R genes, and our results quantify its ceiling: no evaluated method adds function-level discrimination beyond that homology, and the learned sequence features add nothing to it. ESM2 embeddings did keep a high AUROC against developmental receptors in the main comparison, but the within-architecture test showed that this came from separating NLR positives from receptor-kinase negatives, a distinction that NB-ARC detection makes without learning (Lin et al., 2023). Whether a learned signal beyond homology exists is not settled: the recent DREM model reports one on a larger labelled set (Dublino et al., 2026a, a preprint not yet peer-reviewed), which is the right way to pursue the question.

For users the implication is practical. A sequence predictor's output should be read as an inventory of NLR, receptor-kinase and kinase architectures, which annotation tools such as NLRtracker and NLR-Annotator produce more transparently (Steuernagel et al., 2020; Kourelis et al., 2021), and recent tools make the architecture basis explicit (Smith et al., 2025; Liu et al., 2026; Pandey et al., 2026). Prioritisation among receptors needs other evidence, for example expression and functional assays (Brabham et al., 2025). For developers, we recommend three checks before reporting accuracy: identity-clustered splits at or below 30%, negatives matched for architecture and length, and a domain-rule and BLAST baseline in every comparison; the same checks were missing from all 16 recent predictor papers we audited in this journal (Supplementary Material).

This study has limitations. First, experimental labels are scarce and biased: immune and developmental annotations come largely from Arabidopsis and a few crops, and absence of an immune annotation does not prove that a receptor has no immune role; we put receptors with both kinds of evidence in a separate dual-function class rather than forcing a side. Second, the within-architecture test rests on 11 identity clusters, so it can only detect a strong signal; a non-result there is absence of evidence. Third, PRGminer's and DREM's training data are not public, so we could not remove their training proteins from our positives; for PRGminer this can only inflate its sensitivity and does not affect its calls on developmental receptors unless these were in its negative set. Fourth, the ESM2 models were pretrained on UniRef sequences that include most benchmark proteins, though without functional labels. Fifth, architecture was assigned from Pfam domains and a transmembrane heuristic, which miss domains below the gathering threshold. Sixth, the 30%-identity cluster-disjoint protocol does not fully eliminate cross-fold homology (Methods), so the homology-based BLAST result is an upper bound, and the learned methods' failure to exceed it is the relevant comparison. Seventh, the labelled receptors are taxonomically narrow: about 86% of the developmental and matched-immune LRR receptors are from Arabidopsis thaliana, so the within-architecture test is close to an Arabidopsis-only contrast and a held-out-species evaluation is not yet possible. Eighth, the dual-function class is defined by an explicit experimental developmental annotation and so undercounts receptors known to act in both processes but annotated for only one; the immune co-receptor BAK1, for example, falls among the immune positives for want of a qualifying developmental annotation, which if anything makes the immune and developmental classes harder to separate and does not weaken the negative result. Ninth, we tested only the two smallest ESM2 models (8 and 35 million parameters) for CPU feasibility, so the within-architecture non-result bounds what small embeddings carry, not what a larger protein language model might; this is one reason we treat the question of a learned signal beyond homology as undecided rather than closed, and it is a direct target for follow-up on the same benchmark.

Future work follows from these limits: larger sets of receptors with experimentally established functions, including the dual-function class; features from predicted ectodomain structures and ligand-binding residues; and evaluation on complete pan-NLRomes with experimentally tested candidates. We release the benchmark, splits, code and decision rules so that new predictors, including DREM and R-Predictor (Dublino et al., 2026a; Liu et al., 2026), can be tested against architecture-matched negatives before they are applied to discovery.

## Conclusion

Plant R-protein predictors, including the released PRGminer model, label receptor and kinase architecture as resistance genes: they call developmental receptors such as BRI1 and CLAVATA1 R proteins, and against generic proteins they are matched by a domain rule and by protein length. Within one architecture, no method separates immune from developmental receptors robustly; the only nominal signal is homology to known immune receptors, it rests on a single cluster of related proteins and does not generalise to new R genes, and whether a learned signal beyond homology exists is undecided with the receptors labelled today. Predicted R genes from these tools should be treated as receptor inventories, and new predictors should be benchmarked against architecture-matched negatives with identity-controlled splits.

## Data Availability Statement

All data are public. Code, benchmark protein lists and sequences, split files, results, tables and figures are available at REPOSITORY_URL_PLACEHOLDER and will be archived at Zenodo (DOI_PLACEHOLDER) on acceptance. Source data: UniProtKB/Swiss-Prot release 2026_04, QuickGO experimental annotations (downloaded 29 November 2026), RefPlantNLR v20200528 (Zenodo 10.5281/zenodo.3936022, CC BY 4.0), PRGdb 4.0 and PRGdb 5.0 reference R genes (prgdb.org), Pfam 39.0, the Arabidopsis reference proteome UP000006548, and the released PRGminer v0.2.0 model (GitHub usubioinfo/PRGminer, commit 15322bf, GPL-3.0, not redistributed). The audit of 16 Frontiers in Plant Science predictor papers, with per-item scores, is in the Supplementary Material.

## Ethics Statement

This study used only publicly available protein sequences and annotations; no human participants, animals or new plant material were involved, and no ethics approval was required.

## Author Contributions

AUTHOR_1: Conceptualization, Methodology, Software, Formal analysis, Writing – original draft. AUTHOR_2: Validation, Writing – review and editing, Supervision. (CRediT placeholders; to be confirmed by the authors.)

## Funding

FUNDING_PLACEHOLDER (or: The authors declare that no financial support was received for the research and publication of this article.)

## Acknowledgments

Generative AI statement: this study was carried out with the assistance of Claude (Anthropic), an AI system accessed through Claude Code (Opus-family models, identifiers claude-opus-5-5 and claude-opus-4-8 as served during November 2026; https://www.anthropic.com). It was used to help design the analysis, write and run the code, and draft and revise the text. The authors reviewed and verified all content and take full responsibility for it, including every number, citation and conclusion; every reported number is read by a script from a committed results file. The AI system is not and cannot be an author. The full prompts and session logs are available in the code repository.

## Conflict of Interest

The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest.

## References

Altschul SF, Madden TL, Schäffer AA, Zhang J, Zhang Z, Miller W, et al. (1997). Gapped BLAST and PSI-BLAST: a new generation of protein database search programs. *Nucleic Acids Research* 25, 3389-3402. doi: 10.1093/nar/25.17.3389

Andolfo G, Dohm JC, Himmelbauer H (2022). Prediction of NB‐LRR resistance genes based on full‐length sequence homology. *Plant Journal* 110, 1592-1602. doi: 10.1111/tpj.15756

Binns D, Dimmer E, Huntley R, Barrell D, O'Donovan C, Apweiler R (2009). QuickGO: a web-based tool for Gene Ontology searching. *Bioinformatics* 25, 3045-3046. doi: 10.1093/bioinformatics/btp536

Boutrot F, Zipfel C (2017). Function, Discovery, and Exploitation of Plant Pattern Recognition Receptors for Broad-Spectrum Disease Resistance. *Annual Review of Phytopathology* 55, 257-286. doi: 10.1146/annurev-phyto-080614-120106

Brabham HJ, Hernández-Pinzón I, Yanagihara C, Ishikawa N, Komori T, Matny ON, et al. (2025). Discovery of functional NLRs using expression level, high-throughput transformation and large-scale phenotyping. *Nature Plants* 11, 2100-2114. doi: 10.1038/s41477-025-02110-w

Calle García J, Guadagno A, Paytuvi-Gallart A, Saera-Vila A, Amoroso CG, D’Esposito D, et al. (2022). PRGdb 4.0: an updated database dedicated to genes involved in plant disease resistance process. *Nucleic Acids Research* 50, D1483-D1490. doi: 10.1093/nar/gkab1087

Cesari S, Bernoux M, Moncuquet P, Kroj T, Dodds PN (2014). A novel conserved mechanism for plant NLR protein pairs: the "integrated decoy" hypothesis. *Frontiers in Plant Science* 5. doi: 10.3389/fpls.2014.00606

Chen K, Kurgan LA, Ruan J (2007). Prediction of flexible/rigid regions from protein sequences using k-spaced amino acid pairs. *BMC Structural Biology* 7, 25. doi: 10.1186/1472-6807-7-25

Chen Y, Li Z, Li Z (2022). Prediction of Plant Resistance Proteins Based on Pairwise Energy Content and Stacking Framework. *Frontiers in Plant Science* 13, 912599. doi: 10.3389/fpls.2022.912599

Clark SE, Williams RW, Meyerowitz EM (1997). CLAVATA1Gene Encodes a Putative Receptor Kinase That Controls Shoot and Floral Meristem Size in Arabidopsis. *Cell* 89, 575-585. doi: 10.1016/S0092-8674(00)80239-1

Contreras MP, Lüdke D, Pai H, Toghani A, Kamoun S (2023). NLR receptors in plant immunity: making sense of the alphabet soup. *EMBO Reports* 24, EMBR202357495. doi: 10.15252/embr.202357495

Dublino R, Carandente V, Sperlì G, Ercolano M (2026a). DREM: integrating resistance and domain probabilities to prioritize plant immune receptors. **. doi: 10.64898/2026.10.21.760626

Dublino R, Paytuví-Gallart A, Martínez MR, Vigilante F, Carandente V, Sperlì G, et al. (2026b). PRGdb 5.0: a multi-layered resource for plant resistance gene discovery and exploration. *Nucleic Acids Research*, gkag1217. doi: 10.1093/nar/gkag1217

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

Li P, Quan X, Jia G, Xiao J, Cloutier S, You FM (2016). RGAugury: a pipeline for genome-wide prediction of resistance gene analogs (RGAs) in plants. *BMC Genomics* 17, 852. doi: 10.1186/s12864-016-3197-x

Li X, Ma L, Wang Y, Ye C, Guo C, Li Y, et al. (2023). PlantNLRatlas: a comprehensive dataset of full- and partial-length NLR resistance genes across 100 chromosome-level plant genomes. *Frontiers in Plant Science* 14, 1178069. doi: 10.3389/fpls.2023.1178069

Lin Z, Akin H, Rao R, Hie B, Zhu Z, Lu W, et al. (2023). Evolutionary-scale prediction of atomic-level protein structure with a language model. *Science* 379, 1123-1130. doi: 10.1126/science.ade2574

Liu PL, Du L, Huang Y, Gao SM, Yu M (2017). Origin and diversification of leucine-rich repeat receptor-like protein kinase (LRR-RLK) genes in plants. *BMC Evolutionary Biology* 17, 47. doi: 10.1186/s12862-017-0891-5

Liu Z, Wang X, Cao S, Lei T, Chen Z, Zhang M, et al. (2026). Machine learning empowers precise discovery of disease-resistance genes in plants. *Plant Physiology* 201, kiag276. doi: 10.1093/plphys/kiag276

Martin EC, Ion CF, Ifrimescu F, Spiridon L, Bakker J, Goverse A, et al. (2022). NLRscape: an atlas of plant NLR proteins. *Nucleic Acids Research* 51, D1470-D1482. doi: 10.1093/nar/gkac1014

Monteiro F, Nishimura MT (2018). Structural, Functional, and Genomic Diversity of Plant NLR Proteins: An Evolved Resource for Rational Engineering of Plant Immunity. *Annual Review of Phytopathology* 56, 243-267. doi: 10.1146/annurev-phyto-080417-045817

Pandey B, Singh M, Mishra AK (2026). WheatRPred: deep learning framework for predicting disease resistance protein in wheat and its wild relatives. *Journal of Genetic Engineering and Biotechnology* 24, 100700. doi: 10.1016/j.jgeb.2026.100700

Paszke A, Gross S, Massa F, Lerer A, Bradbury J, Chanan G, et al. (2019). PyTorch: An Imperative Style, High-Performance Deep Learning Library. *arXiv*. doi: 10.48550/arXiv.1912.01703

Paysan-Lafosse T, Andreeva A, Blum M, Chuguransky SR, Grego T, Pinto BL, et al. (2024). Pfam protein families database: embracing AI/ML. *Nucleic Acids Research* 53, D523-D534. doi: 10.1093/nar/gkae997

Pedregosa F, Varoquaux G, Gramfort A, Michel V, Thirion B, Grisel O, et al. (2011). Scikit-learn: machine learning in Python. *Journal of Machine Learning Research* 12, 2825-2830. https://jmlr.org/papers/v12/pedregosa11a.html

Rafailidis N, Hallee L, Peleg T, Horger C, Haviland L, Gleghorn JP (2026). Protify: A Benchmarking Platform Revealing Task Dependence and Homology Leakage in Protein Language Model Evaluation. **. doi: 10.64898/2026.11.04.764373

Sarris PF, Cevik V, Dagdas G, Jones JDG, Krasileva KV (2016). Comparative analysis of plant immune receptor architectures uncovers host proteins likely targeted by pathogens. *BMC Biology* 14, 8. doi: 10.1186/s12915-016-0228-7

Sekhwal M, Li P, Lam I, Wang X, Cloutier S, You F (2015). Disease Resistance Gene Analogs (RGAs) in Plants. *International Journal of Molecular Sciences* 16, 19248-19290. doi: 10.3390/ijms160819248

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

**Figure 1.** Study design. Immune positives (experimentally validated NLRs and plant receptors with experimental defence annotation) are contrasted with three negative tiers that remove, in turn, the domain-architecture and length differences between classes; receptors with both immune and developmental evidence form a separate dual-function class. Predictors are evaluated under random and 30%-identity cluster-disjoint cross-validation (ten seeds), once on an external set of newly curated PRGdb 5.0 reference R genes, and on the Arabidopsis proteome.

**Figure 2.** Fraction of proteins called R proteins by the released PRGminer model (default threshold) in each benchmark set. Bars show proportions; error bars are 95% Wilson intervals; numbers above bars give called/total. Developmental receptors: 68/69; dual-function receptors: 17/17.

**Figure 3.** AUROC of predictors under random (blue) and 30%-identity cluster-disjoint (orange) cross-validation. (A) Positives versus generic proteins. (B) Positives versus length-matched generic proteins. (C) Positives versus developmental receptors. (D) Positives versus dual-function receptors. Tier AUROCs are computed within folds and fold-weighted; bars are means over ten seeds and error bars standard deviations. The dotted line marks chance (0.5). The Pfam architecture rule is untrained.

**Figure 4.** Length distributions (log10 residues) of immune positives, developmental receptors and generic proteins. The length difference between positives and generic proteins is a shortcut that length-matched negatives remove.

**Figure 5.** Immune versus developmental leucine-rich-repeat receptors when predictors are trained on this contrast (26 immune, 59 developmental receptors in 11 identity clusters). Filled points are observed fold-weighted AUROCs under cluster-disjoint cross-validation (mean over ten seeds); grey bars span the 5th-95th percentile of the within-subclass label-permutation null, whose 95th percentile is the smallest distinguishable AUROC. The dotted line marks chance (0.5).

**Figure 6.** Released PRGminer applied to the Arabidopsis thaliana proteome (28,880 genes, longest isoform). (A) Fraction of proteins called R in each architecture class, with called/total. (B) Number of R calls per class; proteins with neither receptor nor kinase architecture make up 36% of all calls.

## Tables

**Table 1.** Benchmark composition: number of proteins, median length, number of 30%-identity clusters and receptor-architecture classes per set.

**Table 2.** Released PRGminer calls by set with 95% Wilson intervals, including the external PRGdb 5.0 set.

**Table 3.** AUROCs (fold-weighted, mean ± SD over ten seeds) of all predictors by protocol and negative tier, with cluster-bootstrap intervals in Supplementary Table S2.

**Table 4.** Immune versus developmental LRR receptors trained on that contrast, cluster-disjoint protocol: observed seed-0 AUROC, mean over ten seeds, label-permutation null 95th percentile, permutation p-value and its Holm-corrected value across the six methods, the AUROC when the dominant 30%-identity cluster is removed from both training and evaluation (drop_dominant), and the range of the retrained leave-one-cluster-out jackknife.

**Table 5.** External PRGdb 5.0 reference R genes (<40% identity): released PRGminer call rate and, for each retrained predictor, sensitivity at the threshold giving 95% specificity on held-out generic proteins.
