| method                                     | protocol   |   seeds | auroc_N_gen   | auroc_N_gen_len   | auroc_N_dev   | auroc_matched_nonNLR_vs_Ndev   |
|:-------------------------------------------|:-----------|--------:|:--------------|:------------------|:--------------|:-------------------------------|
| AAC+DPC random forest                      | cluster30  |      10 | 0.991 ± 0.001 | 0.968 ± 0.001     | 0.846 ± 0.007 | 0.330 ± 0.013                  |
| AAC+DPC random forest                      | random     |      10 | 0.995 ± 0.000 | 0.973 ± 0.001     | 0.913 ± 0.002 | 0.363 ± 0.015                  |
| BLAST nearest neighbour                    | cluster30  |      10 | 0.995 ± 0.001 | 0.996 ± 0.001     | 0.836 ± 0.003 | 0.496 ± 0.010                  |
| BLAST nearest neighbour                    | random     |      10 | 0.999 ± 0.002 | 0.999 ± 0.001     | 0.927 ± 0.006 | 0.482 ± 0.023                  |
| CKSAAP SVM (prPred-style)                  | cluster30  |      10 | 0.997 ± 0.001 | 0.989 ± 0.002     | 0.520 ± 0.023 | 0.347 ± 0.017                  |
| CKSAAP SVM (prPred-style)                  | random     |      10 | 0.998 ± 0.000 | 0.993 ± 0.001     | 0.665 ± 0.012 | 0.325 ± 0.009                  |
| DPC-CNN (PRGminer architecture, retrained) | cluster30  |       1 | 0.984         | 0.945             | 0.703         | 0.390                          |
| DPC-CNN (PRGminer architecture, retrained) | random     |       1 | 0.989         | 0.966             | 0.683         | 0.400                          |
| ESM2-35M + LR                              | cluster30  |      10 | 1.000 ± 0.000 | 1.000 ± 0.000     | 0.938 ± 0.003 | 0.532 ± 0.016                  |
| ESM2-35M + LR                              | random     |      10 | 1.000 ± 0.000 | 1.000 ± 0.000     | 0.940 ± 0.002 | 0.512 ± 0.025                  |
| ESM2-8M + LR                               | cluster30  |      10 | 1.000 ± 0.000 | 1.000 ± 0.000     | 0.931 ± 0.003 | 0.512 ± 0.022                  |
| ESM2-8M + LR                               | random     |      10 | 1.000 ± 0.000 | 1.000 ± 0.000     | 0.930 ± 0.004 | 0.476 ± 0.022                  |
| Length only (LR)                           | cluster30  |      10 | 0.961 ± 0.000 | 0.530 ± 0.003     | 0.699 ± 0.006 | 0.284 ± 0.003                  |
| Length only (LR)                           | random     |      10 | 0.961 ± 0.000 | 0.535 ± 0.000     | 0.700 ± 0.001 | 0.282 ± 0.002                  |
| Pfam architecture rule                     | cluster30  |      10 | 1.000 ± 0.000 | 1.000 ± 0.000     | 0.500 ± 0.000 | 0.500 ± 0.000                  |
| Pfam architecture rule                     | random     |      10 | 1.000 ± 0.000 | 1.000 ± 0.000     | 0.500 ± 0.000 | 0.500 ± 0.000                  |