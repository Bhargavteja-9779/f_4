# Response to R08 (full reproduction review) + verifier cycle 4c — author mode, session 16
Author statuses; closure needs the independent verifier. Per standing user instruction only FATAL/MAJOR handled.

| issue | action |
|---|---|
| R08-6 availability contradicts "all data public"/reproducibility claims | Code-on-request is a USER DECISION (STATE/DECISIONS.md, session 16). Text reconciled: "All source data are public (listed below)"; Methods: "In the code (available on request), a single command ... reproduces"; repository pointers reworded. Benchmark is still described and its lists are available on request. |
| R08-7 E3 inner folds random under cluster protocol | Disclosed in Methods. Amendment A11 (pre-registered before running) re-tuned all 6 tuned methods with cluster-disjoint inner folds (scripts/a11_inner_cluster.py -> results/audit/a11_inner_cluster.json): none exceeds its null 95th percentile (seed-0 AUROC 0.66-0.75; ESM2-35M 0.794 -> 0.752 vs 0.789; rf 0.664, p 0.36). Results sentence added. Conclusion unchanged. |
| R08-8 title asserts unsupported negative; MDE optimistic; untested tools | Title -> "Plant resistance-protein predictors track receptor architecture: a homology-controlled benchmark with developmental receptor decoys" (no negative). Abstract: "not evidence of immune function"; "only AUROCs well above 0.71 were reliably detectable". Methods/Results: q95 described as the threshold for p<0.05 with ~50% power at that value, not a minimum detectable effect. ESM2-35M nominal p 0.04 is in Results; under A11 it is 0.752 < 0.789. |
| R11-1 (FATAL) retitle partial | As R08-8. |
| R00-4 v1 PRGdb 4.0 result dropped; "no sign" overclaims | Results now report the v1 result (38/64, 59%) and why the revision used only never-evaluated PRGdb 5.0 refs; "no sign" restricted to "on these sets" and qualified by the lower recall on PRGdb references (78% / 59% vs 99%). |
| R02-1 weak reason for not running DREM etc. | Reason replaced by the real barrier: DREM trained weights only on request; R-Predictor and PlantDRPpred not evaluated; statements about released tools rest on PRGminer alone. Running them remains future work (checklist 15). |
| V2-6 | closed by verifier 4c. |

## Round 2 (after verifier cycle 4d) — author mode
- R08-8 / R11-1: remaining "minimum/smallest detectable" wording replaced at Methods (iii), Results E3, Discussion and Figure 5 legend by "threshold for significance" with ~50% power at the threshold; abstract now gives the full threshold range; Discussion "current predictors answer only the first" -> "the predictors we tested answer the first, while for the second we found no signal beyond close homology".
- R00-4: unsupported explanation removed; text now says recall on PRGdb references was lower than the reported accuracy, so we could not confirm the released model performs as published.
- R02-1: reason for R-Predictor / PlantDRPpred given (identified after all analyses; adding a released tool needs a new amendment; left to future work).
- R08-7 minor: A11 added to the amendment list in Methods; permutation p available only for rf (full null archived) now disclosed.
