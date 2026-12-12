12 December 2026

To the Editors, Frontiers in Plant Science (Plant Bioinformatics section)

Dear Editors,

We submit our manuscript, "Resistance-protein predictors flag receptor architecture, not immune function", for consideration as an Original Research article.

Sequence-based predictors of plant disease-resistance (R) proteins (for example PRGminer, prPred and PlantDRPpred) report accuracies near 100% and are offered to prioritise candidate R genes in crops and wild relatives. We asked what they actually recognise, using receptors with experimental functional evidence and an evaluation that holds out whole 30%-identity sequence clusters. Our findings:

- The released PRGminer model labels {{E1.N_dev.called_R|int}} of {{E1.N_dev.n|int}} experimentally characterised developmental receptors (receptor kinases and receptor-like proteins), including the brassinosteroid receptor BRI1 and the meristem receptor CLAVATA1, as resistance proteins. This matches the tool's architecture-based class scheme; the point is that an "R gene" label denotes receptor architecture, not demonstrated immune function.
- Against generic proteins, a domain-architecture rule (AUROC {{E2.pfam_rule.cluster30.N_gen.mean|f2}}) and protein length alone ({{E2.length_lr.cluster30.N_gen.mean|f2}}) match the learned predictors, so high reported accuracy reflects architecture and length, not immunity.
- Within one architecture (leucine-rich-repeat receptors), no method separates immune from developmental receptors robustly: the one nominal signal is homology, it rests on a single sequence cluster, and it does not generalise to novel R genes, on which homology recovers none while architecture-sensitive embeddings recover most.

The contribution is a pre-registered, experimentally labelled, homology-controlled benchmark and a clear, practical message for the field: predictions from these tools should be read as receptor inventories, and new predictors should be tested against architecture-matched negatives with identity-controlled splits before use. We discuss the recent DREM model and PRGdb 5.0, which pursue the open question of a learned signal beyond homology.

All data are public (UniProt, RefPlantNLR, PRGdb, Pfam); the analysis code and derived benchmark files are available from the corresponding author on reasonable request. Generative AI was used to assist with code and drafting, as disclosed in the manuscript; the authors verified all content and take full responsibility for it. This manuscript is original, is not under consideration elsewhere, and both authors approve submission. We declare no conflicts of interest and received no funding for this work.

We would be pleased to suggest suitable independent reviewers on request.

Corresponding author: Rajay Vedaraj I S (Rajay@vit.ac.in).

Yours sincerely,
Bhargav Teja P N and Rajay Vedaraj I S
Vellore Institute of Technology (VIT), Vellore, Tamil Nadu, India
