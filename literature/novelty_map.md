# E.5 Novelty map — R1 (2026-11-30)
Searches in literature/search_log.csv (OpenAlex; Europe PMC). Patents not searched in patent databases (human check listed).

| Work | Contribution | Missing relative to this study |
|---|---|---|
| prPred 2021; prPred-DRLF 2021; PEC-stacking 2022 (FPS) | new features/classifiers for R proteins | random negatives without R domains; no identity-disjoint evaluation; no hard negatives |
| PlantDRPpred 2024 | <=40% identity validation; BLAST hybrid | negatives not domain-matched; no immune-vs-developmental test |
| PRGminer 2025 (FPS) | DPC-CNN; 8-class receptor typing; released models | negatives lack R domains; random split; untested on developmental receptors |
| Andolfo et al. 2022 (Plant J) | full-length homology for NB-LRR annotation | annotation not function; no ML audit |
| NLR-Annotator 2020; RefPlantNLR/NLRtracker 2021; Resistify 2025 | architecture-based NLR annotation; validated reference set | define NLRs by architecture, do not claim immune function; RLK/RLP receptors not addressed |
| DataSAIL 2025; Protify 2026; DOME 2021; Kapoor & Narayanan 2023 | leakage-aware splitting and evaluation guidance (generic) | not applied to plant immunity; no domain-matched negative design |
| DeepLoc 2.0 (2022) | homology-partitioned PLM predictor (localisation) | different task |
| PROPOSED | experimentally labelled immune vs developmental receptors as hard negatives; three negative tiers incl. length-matched; cluster-disjoint protocol; audit of a released FPS tool; proteome-scale false-call analysis; PLM embeddings tested under the same protocol | no listed work combines these; the immune-vs-developmental receptor test is new to the R-protein prediction literature |

Overlap check with siblings (STATE/siblings.md): none (f_1 conformal selection; f_2 AST label noise; f_3 environment conformal).
