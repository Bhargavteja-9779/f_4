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
| DRPPP 2016; NBSPred 2016; ResCap 2021; RFPDR 2022; RLPredictiOme 2022; rice DL preprint 2023; WheatRPred 2026 | earlier and parallel R/receptor ML predictors | evaluation protocols not audited here (cited, Introduction); none reports function-labelled receptor decoys in its abstract |
| DREM 2026 (preprint); PRGdb 5.0 2026 | learned R-protein prioritisation; expanded curated R-gene reference set (used here as external set) | DREM model not evaluated here (released after pre-registration); claims a learned signal beyond motifs on a larger labelled set |
| PRGdb 3.0 / DRAGO 2 2018; Sekhwal 2015 (RGA concept) | domain-based R-gene analogue annotation | the 'receptor inventory' message restates the RGA concept for ML predictors; cited as such |
| Sidorczuk 2022; Paul 2026; Bernett 2026 | negative-set and homology/length bias controls in AMP and PPI prediction | our protocol follows these (stated in Discussion); novelty is the plant immune application with function-labelled decoys and proteome consequence |
| Kourelis & van der Hoorn 2018 | nine mechanisms of cloned R genes | non-receptor R genes are out of scope for architecture-based predictors (Introduction; external misses Lr14a, Rph3) |
| PROPOSED | experimentally labelled immune vs developmental receptors as hard negatives; three negative tiers incl. length-matched; cluster-disjoint protocol; audit of a released FPS tool; proteome-scale false-call analysis; PLM embeddings tested under the same protocol | no listed work combines these; the immune-vs-developmental receptor test is new to the R-protein prediction literature |

Overlap check with siblings (STATE/siblings.md): none (f_1 conformal selection; f_2 AST label noise; f_3 environment conformal).
