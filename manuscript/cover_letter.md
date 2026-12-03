COVER_LETTER_DATE_PLACEHOLDER

To the Editors, Frontiers in Plant Science (Plant Bioinformatics section)

Dear Editors,

We submit our manuscript, "Plant resistance-protein predictors track receptor architecture: a homology-controlled benchmark with developmental receptor decoys", for consideration as an Original Research article.

Sequence-based predictors of plant disease-resistance (R) proteins (for example PRGminer, prPred and PlantDRPpred) report accuracies near 100% and are offered to prioritise candidate R genes in crops and wild relatives. We asked what they actually recognise, using receptors with experimental functional evidence and an evaluation that holds out whole 30%-identity sequence clusters. Our findings:

- The released PRGminer model labels {{E1.N_dev.called_R|int}} of {{E1.N_dev.n|int}} experimentally characterised developmental receptor kinases, including the brassinosteroid receptor BRI1 and the meristem receptor CLAVATA1, as resistance proteins. This matches the tool's architecture-based class scheme; the point is that an "R gene" label denotes receptor architecture, not demonstrated immune function.
- Against generic proteins, a domain-architecture rule (AUROC {{E2.pfam_rule.cluster30.N_gen.mean|f2}}) and protein length alone ({{E2.length_lr.cluster30.N_gen.mean|f2}}) match the learned predictors, so high reported accuracy reflects architecture and length, not immunity.
- Within one architecture (leucine-rich-repeat receptors), only homology transfer separates immune from developmental receptors beyond a permutation null, and only within one receptor family: refitted without that family it falls to {{E3_dropdom.methods.blast_nn.cluster30.obs_seed0|f2}}. No learned sequence features pass the same test, and on distant R genes homology recovers none while architecture-sensitive embeddings recover most.
- On five crop proteomes the released model called {{E5.n_called_total_crops|int}} proteins R; of those with an experimentally characterised relative, {{E5.frac_dev_id40_crop_range|ci0pct}} are closest to a developmental receptor, and the model's score does not distinguish them.

The contribution is a pre-registered, experimentally labelled, homology-controlled benchmark and a clear, practical message for the field: predictions from these tools should be read as receptor inventories, and new predictors should be tested against architecture-matched negatives with identity-controlled splits before use. We discuss the recent DREM model and PRGdb 5.0, which pursue the open question of a learned signal beyond homology.

All data are public (UniProt, RefPlantNLR, PRGdb, Pfam) and the code, splits and exact numbers will be made available by the corresponding author on request. The study used generative AI (Claude) for code and drafting, disclosed in the manuscript; the authors verified all content. This manuscript is original, is not under consideration elsewhere, and all authors approve submission. We declare no competing interests and received no funding for this work.

Suggested reviewers (to be completed by the authors, ensuring no conflicts): SUGGESTED_REVIEWER_1, SUGGESTED_REVIEWER_2, SUGGESTED_REVIEWER_3.

Corresponding author: AUTHOR_2 (Vellore Institute of Technology, Vellore, India; CORRESPONDING_EMAIL_PLACEHOLDER).

Yours sincerely,
P N Bhargav Teja and AUTHOR_2
Vellore Institute of Technology (VIT), Vellore, Tamil Nadu, India
