# E.5 Novelty map (prior-art defence) — 2026-11-29
Searches: literature/search_log.csv (OpenAlex, Europe PMC full-text boolean queries). Europe PMC '"conformal prediction" AND "genomic selection"' -> 2 hits (both reviews: BMC Bioinformatics 2026 systematic review; New Phytol 2026 Mul-PheG2P mentions conformal only in passing per abstract). '"conformal" AND "breeding value"' -> 2 hits (irrelevant). OpenAlex 'conformal prediction plant breeding' -> no breeding-genomics hit in top 8. Patents: not searched in full-text patent DBs (Google Patents not scripted); USPTO hit in WebSearch was a generic molecular breeding patent without conformal content. Human to re-check patents (AUTHOR_VERIFICATION_CHECKLIST).

| Work | Its contribution | What it lacks relative to this study |
|---|---|---|
| Scutari et al. 2016 (PLoS Genet) | accuracy (r) declines with genetic distance | no intervals, no coverage, no selection error control |
| Werner et al. 2020; Riedelsheimer 2013; Lorenz & Smith 2015 | random CV inflated by structure; across-family accuracy lower | point metrics only |
| VanRaden 2008; Rincent 2012 | model-based PEV/reliability | calibration of PEV-based intervals never checked; assumes correct model |
| Perez & de los Campos 2014 (BGLR); Sun et al. 2026 (BNN, TAG) | Bayesian posterior/credible intervals | coverage not validated, particularly under family/year shift |
| EasyGeSe 2025 | multi-species benchmark datasets | random CV, r only |
| Pan 2024; Wang 2026; Marmo 2026 (all FPS) | point metrics insufficient; decision-level diagnostics; classification for advancement | no guaranteed error rate (FDR) for advancement; no calibrated uncertainty |
| Hou et al. 2024 (Nat Genet); Ding et al. 2023 (Nature) | context/distance-dependent PGS accuracy; context-specific intervals (parametric) | human genetics, parametric; no distribution-free guarantee; not breeding |
| Lei 2018; Romano 2019 (CQR) | split conformal, adaptive intervals | exchangeability; fails under family shift (to be shown) |
| Tibshirani 2019; Barber 2023 | weighted conformal under shift | density ratio in marker space; no genetics-informed weights |
| Dunn et al. 2023; Lee et al. 2025 (arXiv) | conformal for hierarchical/grouped data; selection with e-values | generic; treat groups as exchangeable; no relatedness-dependent scale; not applied to breeding |
| Jin & Candes 2023/2025; Bai 2025 (JCIM) | conformal selection with FDR | not plant breeding; exchangeable or known-weight settings |
| PROPOSED | (1) coverage audit of model-based and conformal intervals under three breeding shift types on >=3 crops; (2) relatedness-normalised, group-structured conformal calibration (nonconformity = residual / GBLUP prediction-error SD; calibration residuals from leave-group-out fits so that calibration relatedness matches deployment relatedness); (3) FDR-controlled line advancement via conformal p-values from the same calibration; (4) mechanism: coverage vs genomic relationship to the training set | No listed work combines a breeding-shift coverage audit, a relatedness-derived nonconformity scale and FDR-controlled advancement. Element (2) is closest to Dunn 2023 (group-level calibration) and Lei 2018 (locally weighted residuals); it is tested directly against both as baselines, and if it is not better the paper reports which simpler scheme suffices. |

Risk: a reviewer may argue (2) is "normalised split conformal with a particular scale". Defence: the scale is a closed-form function of the genomic relationship matrix that encodes the known biology of accuracy decay (Habier 2007; Scutari 2016), and the calibration design (leave-group-out) is what makes it valid under family shift; both are ablated separately.
