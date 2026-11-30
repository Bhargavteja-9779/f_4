|   auroc_N_gen |   auroc_N_gen_len |   auroc_N_dev |   auprc_N_gen |   prgdb_sens_at_spec95_Ngen | method                                     |
|--------------:|------------------:|--------------:|--------------:|----------------------------:|:-------------------------------------------|
|         0.938 |             0.518 |         0.838 |         0.262 |                       0.219 | Length only (LR)                           |
|         0.99  |             0.971 |         0.928 |         0.952 |                       0.453 | AAC+DPC random forest                      |
|         0.999 |             0.997 |         0.726 |         0.988 |                       0.5   | CKSAAP SVM (prPred-style)                  |
|         1     |             1     |         0.922 |         0.999 |                       0.594 | ESM2-8M + LR                               |
|         1     |             1     |         0.909 |         1     |                       0.609 | ESM2-35M + LR                              |
|         1     |             1     |         0.943 |         1     |                       0.516 | BLAST nearest neighbour                    |
|         0.989 |             0.949 |         0.753 |         0.916 |                       0.406 | DPC-CNN (PRGminer architecture, retrained) |