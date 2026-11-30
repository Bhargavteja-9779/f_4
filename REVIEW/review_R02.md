# Review R02 (round 2): novelty and prior art

Reviewer role: novelty and prior-art reviewer. Manuscript: "Plant resistance-protein predictors recognise receptor architecture, not immune function" (manuscript/manuscript.md), Frontiers in Plant Science, Original Research.

Materials read: manuscript/manuscript.md, literature/novelty_map.md, literature/gap_statement.md, literature/candidates.md, literature/matrix.csv, literature/search_log.csv, tables/*.md, supplementary/ listing, REVIEW/real_reviewer_patterns.md (Section 2). I did not read STATE/, benchmark/ or earlier reviews and responses.

## 1. My literature search (done fresh, 2026-11-30)

Sources: the OpenAlex works API (about 40 queries), the Europe PMC REST API (about 12 queries, including preprints, sorted by date), and the web (2 searches). I fetched abstracts for every candidate through OpenAlex. I tried twice to get the full text of the DREM preprint on bioRxiv and was refused both times (HTTP 429). My statements about DREM therefore rest on its abstract only.

Queries covered:
- R-protein and R-gene ML predictors: PRGminer, prPred, PlantDRPpred, DRPPP, WheatRPred, R-Predictor, and "deep learning resistance gene prediction".
- Audits and critiques: "negative set" with bias, shortcut or leakage; "hard negatives"; "domain-matched"; "developmental" together with predictor names (BRI1, CLAVATA, ERECTA).
- NLR annotation benchmarks: NLR-Annotator, NLRtracker, Resistify, RGAugury, DRAGO.
- PLMs for NLRs and immune receptors.
- Benchmarks of RLK and RLP function prediction.
- Shortcut learning and negative-selection bias in protein-function classifiers, including length bias and property-matched negatives.

**Bottom line.** I found no paper that audits a plant R-protein predictor against receptors of the same architecture with non-immune (developmental) roles, or that evaluates R-protein predictors with identity-clustered splits and domain- or length-matched negatives. A Europe PMC full-text query linking any R-predictor name to BRI1, CLAVATA, ERECTA or "developmental" returned nothing relevant. The core empirical contribution is therefore new. Its novelty is reduced in three ways:

1. The general method is already published, almost step for step, in other protein-classification fields: homology control, length-matched negatives, a length-only classifier, and a frozen ESM-2 baseline.
2. The R-gene field has long called domain-based hits "resistance gene analogs" (RGAs), so the take-home message partly restates an existing concept.
3. Several directly relevant 2026 R-protein predictors are not cited or tested, including one that is now built into PRGdb 5.0.

## 2. Overlapping papers and how much each reduces novelty

The table uses Low, Moderate and High for how much each paper reduces novelty.

| # | Paper (DOI) | What it did | Overlap with this manuscript | Novelty reduction | Cited in manuscript? |
|---|---|---|---|---|---|
| 1 | Paul, Dip, Shehu, Moni 2026, "Quantifying Homology and Length Bias in Antimicrobial Peptide Prediction", bioRxiv (10.64898/2026.11.18.767483) | Controlled protocol for AMP classifiers: homology-separated splits plus length-matched negatives. A length-only classifier separates the benchmark far above chance. Matching cut MCC from 0.834 to 0.661. A frozen ESM-2 embedding overtook the ensemble. Proposes a minimum reporting standard. | Almost the same method: homology control, length-matched negative tier, length-only baseline, frozen ESM-2, "near-perfect published accuracy is a shortcut" framing, and reporting recommendations. Differs in field (AMPs vs plant R proteins) and lacks a function-vs-architecture hard-negative tier. | **Moderate–High for the methodological contribution**; none for the plant-specific findings. Posted 12 days before this review, so it is contemporaneous, but it must be cited and the protocol cannot be claimed as new. | No |
| 2 | Sidorczuk et al. 2022, Brief Bioinform (10.1093/bib/bbac343) | 660 models; shows that negative-data sampling drives AMP benchmark results and that all published AMP benchmarks are biased. | Establishes the "negative-set choice inflates and biases predictor benchmarks" argument, using re-implementations of published architectures, as this manuscript does. | **Moderate** (concept and design precedent) | No |
| 3 | Bernett, Spannagl, Ås, List 2026, arXiv (10.48550/arxiv.2609.10193) | Audits shortcuts in PPI datasets: random-split topology leakage; residual shortcuts from functional relatedness and taxonomy after overlap removal; bias-minimising negative sampling. | Same shortcut-audit framing and remedy (similarity-aware splitting plus matched negatives), applied to PPIs. | Low–Moderate | No |
| 4 | Hou, Shen, Zhang 2026, Genome Biol (10.1186/s13059-026-04164-1) | Shows a phase-separating-protein benchmark is confounded by taxonomy and disorder composition; builds a disorder-matched benchmark; re-benchmarks 19 predictors. | Property-matched negatives to remove a shortcut, then re-ranking of published predictors. This is the same design logic as the N_gen_len and N_dev tiers. | Low–Moderate | No |
| 5 | Park and Marcotte 2012, Nat Methods (10.1038/nmeth.2259) | Classic demonstration that component-level leakage inflates pair-input predictors. | General precedent for leakage-inflated bioinformatics benchmarks. | Low | No |
| 6 | Youngs et al. 2014, PLoS Comput Biol (10.1371/journal.pcbi.1003644) (NoGO) | Negative-example selection for GO function prediction; the open-world problem of "absence of annotation is not a negative". | Directly relevant to the N_dev definition ("no defence annotation at any evidence level"), which is a heuristic negative. | Low (but it is needed for the label-validity discussion) | No |
| 7 | Dublino et al. 2026, bioRxiv (10.64898/2026.10.21.760626), DREM | BiLSTM-attention R classifier plus domain classifier. Claims to learn "compositional properties ... rather than predefined motifs". Beats PRGminer (MCC 0.938 vs 0.820) on 15,000 held-out proteins. Recovers non-receptor R genes, and 992 high-scoring proteins have no Pfam domain. | The newest and most direct competitor to PRGminer. It explicitly claims a signal beyond domain architecture, which is exactly what this manuscript says current predictors lack. Not tested here. The abstract does not say whether its negatives are domain-matched or its splits identity-controlled. | Low on novelty (it is not an audit). **High on scope**: the title's generalisation to "predictors" is untested for the current state of the art. | No |
| 8 | Dublino et al. 2026, Nucleic Acids Res (10.1093/nar/gkag1217), PRGdb 5.0 | Integrates DREM as an "AI-assisted prioritization layer". Expands the curated reference set from 199 to 462 experimentally supported R proteins. | The manuscript uses PRGdb 4.0 for its external set (64 genes). A larger, newer curated external set exists, and the database the authors rely on now ships an ML prioritiser of exactly the kind they criticise. | Low on novelty; Moderate on currency of the external validation | No (4.0 cited) |
| 9 | Liu et al. 2026, Plant Physiol (10.1093/plphys/kiag276), ESM-LRR / R-Predictor | PLM (ESM-based) LRR detector plus R-Predictor, which annotates 15 domain topologies (F1 0.89 RLK, 0.88 NLR) and combines them with expression to prioritise grape R candidates. | (a) A published PLM-based R-gene tool, which matters for the claim that PLM embeddings were "tested under the same protocol" for the first time. (b) Already practises the manuscript's recommendation of architecture inventory plus expression evidence. literature/matrix.csv misclassifies it as a "review". | Low–Moderate (it pre-empts part of the practical recommendation) | No |
| 10 | Pandey, Singh, Mishra 2026, J Genet Eng Biotechnol (10.1016/j.jgeb.2026.100700), WheatRPred | CNN/BiLSTM/Transformer R-protein classifier, 95–97% accuracy, offered for breeding. | Another 2026 predictor of the audited type, which strengthens the motivation. It is listed in literature/gap_statement.md but missing from the manuscript. | None (supports motivation) | No |
| 11 | Sekhwal et al. 2015, Int J Mol Sci (10.3390/ijms160819248); Li et al. 2016 RGAugury, BMC Genomics (10.1186/s12864-016-3197-x); Osuna-Cruz et al. 2018 PRGdb 3.0/DRAGO 2, NAR (10.1093/nar/gkx1119) | Establish the "resistance gene analog" concept and domain-based RGA pipelines that classify NBS, RLK, RLP and TM-CC candidates as *analogs*, not functional R genes. | The manuscript's take-home message ("candidate lists should be read as receptor inventories") is the RGA concept that the annotation community has used for a decade. The new part is measuring that ML predictors do no better than RGA calling. | **Moderate** for the conceptual conclusion | No |
| 12 | Pal et al. 2016 DRPPP, Comput Biol Med (10.1016/j.compbiomed.2016.09.008); Kushwaha et al. 2015 NBSPred, Bioinformatics (10.1093/bioinformatics/btv714); Simón et al. 2022 RFPDR, PeerJ (10.7717/peerj.11683); Kushwaha et al. 2021 ResCap, Bioinform Adv (10.1093/bioadv/vbab033); Dhiman et al. 2023 rice MLP, bioRxiv (10.1101/2023.11.25.568625); Silva et al. 2022 RLPredictiOme, IJMS (10.3390/ijms232012176) | Earlier ML R-protein and receptor predictors. RFPDR uses RefPlantNLR positives and removes negatives whose BLAST best hit is a defence protein. RLPredictiOme trains a stage that separates RLPs from RLKs. | They do not reduce novelty, but the manuscript's sweeping statements about "the published evaluations" ("Only PlantDRPpred evaluated at 40% identity", "none used negatives that share domains") are made without them. | None (completeness and positioning) | No |
| 13 | Andolfo et al. 2022 (10.1111/tpj.15756); Kourelis et al. 2021 (10.1371/journal.pbio.3001124); Steuernagel et al. 2020; Gahlot et al. 2024 (10.1002/pmic.202400261); Duhan and Kaundal 2025 | Already in the manuscript and the novelty map. | As described in novelty_map.md. Gahlot 2024 is the only prior R predictor with a ≤40% identity validation set, but with domain-free negatives. | Low (correctly positioned) | Yes |
| 14 | Ledesma-Dominguez et al. 2026, Front Bioinform (10.3389/fbinf.2026.2010708) | Perspective on homology bias and the epistemic limits of protein-function benchmarks. | Supports the Discussion's argument; no empirical overlap. | None | No |

**Net novelty after the search.** What is new:
- The specific test: experimentally labelled developmental receptors of the same architecture used as hard negatives.
- The audit of the released PRGminer model on that test.
- The proteome-scale false-call analysis.
- The finding that ESM2's apparent robustness came from NLR-versus-RLK architecture.

What is not new:
- The evaluation protocol itself: cluster-disjoint splits, a length-matched tier, length-only, BLAST and domain baselines, and frozen-PLM features. It exists, nearly identically, for AMPs (item 1), and in spirit for PPIs, phase separation and AMPs (items 2–4).
- The practical message that domain-based R candidates are "analogs" (item 11).

The manuscript and novelty_map.md present the protocol as a contribution and list only generic leakage papers (DataSAIL, DOME, Kapoor, Protify) as methodological precedent. That understates the prior art.

## 3. Sentence-by-sentence check of the novelty claims

| Location | Claim | Verdict |
|---|---|---|
| Abstract, sentence 1 | Predictors "are evaluated against negative sets of proteins that lack the domains typical of immune receptors." | Supported for PRGminer and prPred (prPred's negatives are random same-species proteins). It is a generalisation for the field: RFPDR filters negatives by defence BLAST hits, and DREM's and WheatRPred's negatives are unspecified in their abstracts. Change to "the predictors we examined" or document each tool. |
| Abstract, final sentences | "Current predictors therefore identify receptor architecture and length ... and do not identify immune function." | Overgeneralised. It holds for PRGminer (released) and for re-implementations. Untested for DREM, which claims non-domain signal, and for R-Predictor, WheatRPred and PlantDRPpred as released. Restrict to the predictors tested, or test DREM and PlantDRPpred. |
| Intro ¶1 | List of predictors (prPred, prPred-DRLF, PEC-stacking, PlantDRPpred, PRGminer). | Incomplete: DRPPP 2016, NBSPred 2015, RFPDR 2022, ResCap 2021, WheatRPred 2026, R-Predictor 2026 and DREM 2026 are missing. |
| Intro ¶2 | Architecture "which ... annotation tools ... already do without any learning." | Correct. It should also cite the RGA concept and pipelines (RGAugury, DRAGO 2), which make the same point. |
| Intro ¶3 | "Only PlantDRPpred evaluated at 40% identity." | Plausible for the five cited tools. Not verified against RFPDR, DRPPP, WheatRPred or DREM. Qualify as "Of the predictors we examined". |
| Intro ¶3 | "In a full-text audit of 16 recent FPS articles ... (benchmark/rubric_scores.csv) none used identity-clustered splits ... none used negatives that share domains." | Unverifiable as presented. The file is not part of the supplementary material, and the inclusion criteria and article list are not given. It is also restricted to one journal, so it cannot support field-wide statements. |
| Discussion ¶2 | "The same pattern has been described for other protein predictors ... (Kapoor; Joeres; Rafailidis)." | Under-cited. The closest precedents (Sidorczuk 2022; Paul et al. 2026; Bernett 2026; Hou 2026) are missing. Paul et al. 2026 also reports that a frozen ESM-2 *looks* most robust after length and homology control. Here the opposite interpretation (an architecture shortcut) was reached, and the contrast is worth discussing. |
| Discussion ¶5 | Recommendation: "treat output as an inventory ... prioritisation needs other evidence, e.g. expression (Brabham 2025)." | Already practised by R-Predictor (Liu 2026: architecture annotation plus expression) and implied by the RGA concept. Cite both and present the recommendation as quantified support, not a new proposal. |
| Discussion ¶7 | "Our benchmark provides the protocol to test that"; "We release the benchmark ... so that new predictors can be tested against architecture-matched negatives." | The released benchmark is a genuine resource. The "protocol" is not new (see Section 2, item 1). |
| Conclusion | "neither PRGminer nor retrained ... predictors identify immune function." | Within scope, because it names the methods tested. Keep this wording and use it in the title and abstract too. |
| novelty_map.md, "PROPOSED" row | "no listed work combines these; the immune-vs-developmental receptor test is new." | The second half is confirmed by my search. The first half holds only because the list omits the AMP, PPI and phase-separation audits and the 2026 R predictors. |

## 4. Real-reviewer checklist (REVIEW/real_reviewer_patterns.md, Section 2), novelty-relevant items

| Item | Status |
|---|---|
| #1 Incremental | Partly. The protocol is borrowed; the plant-biology test is new. The conceptual advance must be stated as the immune-vs-developmental result, not the protocol. |
| #2 Missing prior work | **Fails.** See items 1–12 above. |
| #3 Practical utility | Adequate; the receptor-inventory message is actionable but not new (RGA). |
| #4 Actionable guidelines | Met (three developer checks). Should be aligned with the Paul et al. 2026 reporting standard. |
| #5 Ground truth | N_dev relies on absence of immune annotation; NoGO-type open-world caveat should be cited. Elsewhere this is well handled by excluding any-evidence defence annotations. |
| #6 Negatives | This is the paper's strength. |
| #7 Taxonomic bias | Acknowledged in the Limitations. |
| #8 Class balance | Addressed by the proteome analysis. |
| #9 Dataset construction | Adequate. The RefPlantNLR count is inconsistent: Methods say 415, Table 1 has 347, and the gap statement says 481. |
| #10–14 Splits and leakage | Handled. Overlap with ESM2 pretraining data is acknowledged. |
| #15 Simple baselines | Met (BLAST, Pfam, length). |
| #16 SOTA competitors | **Fails.** DREM, PRGdb 5.0's DREM layer, R-Predictor, WheatRPred, and the released PlantDRPpred and prPred servers are not tested. |
| #17 Like-for-like | Reasonable. One-seed DPC-CNN is acknowledged. |
| #18 Competitor configuration | PRGminer is run at its default threshold; acceptable. |
| #19 Ablations | Met (negative tiers act as ablations). |
| #20–23 Statistics | Not in my remit. Note that E3 rests on 15 clusters (13 developmental clusters, 52 of 68 developmental receptors being LRR-RLKs), which caps the strength of the "not separable" claim. |
| #24 External set | PRGdb 4.0 is outdated relative to PRGdb 5.0 (462 curated). |
| #25 Wet lab | Not applicable to an audit. |
| #26 OOD | Covered by cluster-disjoint evaluation. |
| #27 Deployment | Met (Arabidopsis proteome). |
| #28 Biology | Good (BRI1/CLV1/ERECTA cases). |
| #29 Circularity | The Pfam rule scores 1 against N_gen by construction; the authors say so. |
| #30 Confidence | Not reported for PRGminer scores (it uses a default threshold only); minor. |
| #31–33 Reproducibility | Not in my remit. benchmark/rubric_scores.csv is cited but is not in supplementary/. |
| #34 Overclaiming | Title and abstract generalise beyond the tools tested (see R02-5). |
| #35 Clarity | Minor reference-formatting defects (R02-10). |

## 5. Issues

**R02-1: MAJOR.** The current R-protein predictors are not cited or tested.
- **Location:** Intro ¶1; Discussion ¶1; title.
- **Evidence:** DREM (10.64898/2026.10.21.760626) and PRGdb 5.0 (10.1093/nar/gkag1217), which integrates DREM. R-Predictor/ESM-LRR (10.1093/plphys/kiag276). WheatRPred (10.1016/j.jgeb.2026.100700). DREM claims to learn non-domain signal and to beat PRGminer.
- **Why it matters:** A paper whose title generalises to "plant R-protein predictors" must test, or at least engage with, the predictor that claims to do what the paper says none does.
- **Fix:** Cite and discuss all four. Score N_dev, N_gen_len and the locked set with DREM (via PRGdb 5.0 or its release) and R-Predictor if available. Otherwise restrict the title and abstract to the tested methods.
- **Needs experiment:** y.

**R02-2: MAJOR.** The methodological precedent from other fields is uncited, and the protocol is implicitly claimed as new.
- **Location:** Discussion ¶2 and ¶7; novelty_map.md.
- **Evidence:** Paul et al. 2026 (10.64898/2026.11.18.767483) applies homology control, length-matched negatives, a length-only classifier and frozen ESM-2. Sidorczuk et al. 2022 (10.1093/bib/bbac343); Bernett et al. 2026 (10.48550/arxiv.2609.10193); Hou et al. 2026 (10.1186/s13059-026-04164-1); Park and Marcotte 2012 (10.1038/nmeth.2259).
- **Why it matters:** Readers and editors will see the protocol as transplanted, and failing to cite the transplant source is a standard rejection reason.
- **Fix:** Cite these papers. State that the protocol follows these precedents and that the contribution is the architecture-matched, function-contrasting negative tier and the plant-immunity findings. Contrast the ESM-2 result with Paul et al. 2026.
- **Needs experiment:** n.

**R02-3: MAJOR.** The take-home conclusion restates the established "resistance gene analog" concept without acknowledging it, and does not engage with PRGminer's own Phase II receptor-class typing.
- **Location:** Abstract (last sentences); Discussion ¶5; Conclusion.
- **Evidence:** Sekhwal et al. 2015 (10.3390/ijms160819248); RGAugury (10.1186/s12864-016-3197-x); PRGdb 3.0/DRAGO 2 (10.1093/nar/gkx1119). PRGminer Phase II itself outputs architecture classes.
- **Why it matters:** It overstates novelty, and annotation-community reviewers will object that domain-based R calls are already understood as analogs.
- **Fix:** Cite the RGA literature. Reframe the finding as showing quantitatively that ML predictors add nothing over RGA calling and are marketed as functional R prediction. Discuss PRGminer Phase I vs Phase II.
- **Needs experiment:** n.

**R02-4: MODERATE.** Earlier R and receptor ML predictors are omitted, yet field-wide statements are made about "published evaluations".
- **Location:** Intro ¶1 and ¶3.
- **Evidence:** DRPPP (10.1016/j.compbiomed.2016.09.008), NBSPred (10.1093/bioinformatics/btv714), RFPDR (10.7717/peerj.11683; it filters negatives by defence BLAST hits), ResCap (10.1093/bioadv/vbab033), rice MLP (10.1101/2023.11.25.568625), RLPredictiOme (10.3390/ijms232012176).
- **Why it matters:** "Only PlantDRPpred ..." and "none used negatives that share domains" are unverified for these tools.
- **Fix:** Cite them. Add a supplementary table of every R predictor with its negative-set construction and split protocol. Qualify the claims to "of the N predictors examined".
- **Needs experiment:** n.

**R02-5: MODERATE.** The title and abstract overgeneralise from one released tool plus re-implementations.
- **Location:** Title; Abstract; Discussion ¶1.
- **Evidence:** Only PRGminer was run as released. PlantDRPpred has a public release (Zenodo 10.5281/zenodo.19880949, and a web server), and prPred has a web server. "Every alternative we tried" covers re-implementations only.
- **Why it matters:** Re-implementations may differ from the released tools. Generalising to "predictors" invites rejection under the over-claiming pattern (#34).
- **Fix:** Audit at least one more released tool (PlantDRPpred, or DREM) on N_dev, or change the title to, for example, "A released plant R-protein predictor and re-implemented alternatives recognise receptor architecture, not immune function".
- **Needs experiment:** y.

**R02-6: MODERATE.** The audit of 16 Frontiers in Plant Science articles that underpins the gap claim cannot be verified.
- **Location:** Intro ¶3 (benchmark/rubric_scores.csv).
- **Evidence:** The file sits outside supplementary/. No inclusion criteria, search date or article list are given in the manuscript. It covers one journal only.
- **Why it matters:** It is the only quantitative support for the claims that no study uses identity-clustered splits or domain-sharing negatives.
- **Fix:** Add the article list (DOIs), inclusion criteria and rubric as a supplementary table, or drop the sentence. Do not generalise beyond FPS.
- **Needs experiment:** n.

**R02-7: MODERATE.** The external set is based on an outdated database version.
- **Location:** Methods (Identity clusters, splits and external set); Table 2; Table 5.
- **Evidence:** PRGdb 5.0 (10.1093/nar/gkag1217) expanded the curated reference set from 199 to 462 experimentally supported proteins. The manuscript uses PRGdb 4.0, keeping only 64 genes.
- **Why it matters:** The external sensitivity estimates (22–61%, PRGminer 59%) rest on a small, superseded set.
- **Fix:** Rebuild the external set from the PRGdb 5.0 curated references, applying the same <90% identity filter and a single evaluation, or justify keeping 4.0 and state that 5.0 exists.
- **Needs experiment:** y.

**R02-8: MODERATE.** The claim "not separable" or "do not identify immune function" is framed as a positive finding, but it is absence of evidence from 13–15 clusters.
- **Location:** Abstract; Results (E3); Conclusion.
- **Evidence:** Table 1: N_dev has 68 proteins in 13 clusters, 52 of them LRR-RLKs. E3 has 15 clusters. DREM claims to recover non-domain signal.
- **Why it matters:** The novelty claim is strongest only for "no evidence with current labels". A reader could take it as proof of impossibility.
- **Fix:** Rephrase the title, abstract and conclusion as "no detectable separation with current experimentally labelled receptors". Report the minimum detectable AUROC given 15 clusters.
- **Needs experiment:** n.

**R02-9: MINOR.** The novelty map, matrix and gap statement contain errors and omissions.
- **Location:** literature/matrix.csv; literature/novelty_map.md; literature/gap_statement.md.
- **Evidence:** R-Predictor (kiag276) is labelled a "review". PlantDRPpred is attributed to "Jain et al." (the authors are Gahlot et al.). WheatRPred appears in the gap statement but not in the manuscript or novelty map. Items 1–12 of Section 2 are absent.
- **Why it matters:** These files are the claimed basis for the novelty statement.
- **Fix:** Correct the entries and add the papers in Section 2 with DOIs.
- **Needs experiment:** n.

**R02-10: MINOR.** There are reference formatting errors.
- **Location:** References.
- **Evidence:**
  - Cesari 2014 title has mojibake ("â€œintegrated decoyâ€").
  - Jones and Dangl 2006 title is truncated to "plant immune system".
  - Gómez-Gómez and Boller 2000 title is truncated to "FLS2".
  - Rafailidis 2026 has an empty venue ("**").
  - Song 1995 has a broken line break.
  - Holm is formatted inconsistently.
- **Why it matters:** These are copy-editing errors that look careless to editors.
- **Fix:** Correct the titles and venues from the DOIs.
- **Needs experiment:** n.

**R02-11: MINOR.** Some numbers are inconsistent between sections.
- **Location:** Abstract vs Results; Methods vs Table 1.
- **Evidence:**
  - The same 67/68 is given as 98.5% in the Abstract and "99%" in Results.
  - RefPlantNLR is described as "415" in Methods, 347 are used in Table 1, and the gap statement says 481.
- **Why it matters:** Readers cannot tell how many positives came from each source.
- **Fix:** Use one value and explain the filtering from 415 to 347 (duplicates, architecture, clustering?).
- **Needs experiment:** n.

There are 8 MAJOR or MODERATE issues, so no explanation of a shortfall is needed.

## 6. Scores

| Criterion | Score (1–10) |
|---|---|
| Novelty | 5. The plant-specific test is new; the protocol and the take-home message have clear precedents. |
| Rigour | 6 |
| Statistics | 6 |
| Reproducibility | 7 |
| Clarity | 7 |
| Journal fit | 7 |

## 7. Recommendation

**Major revision.** The core finding survived a thorough search: no prior work tests R-protein predictors against developmental receptors of the same architecture. That finding is publishable in Frontiers in Plant Science, which also published PRGminer.

The paper currently overstates its novelty in three ways:
1. It omits the near-identical evaluation protocols already published for AMPs and other protein classifiers.
2. It does not acknowledge that "domain hit = resistance gene analog, not R gene" is established.
3. It generalises to "predictors" without testing or citing the 2026 tools, especially DREM in PRGdb 5.0, which claim exactly the non-architectural signal the authors deny.

Fixing R02-1 to R02-3, at minimum by citing and reframing, and ideally by scoring DREM or PlantDRPpred on the developmental receptors, is required.
