| method                    | protocol         |   obs_seed0 |   seed_mean |   null_q95 |   p_perm |   p_holm |   drop_dominant | jackknife   | boot_ci95   |
|:--------------------------|:-----------------|------------:|------------:|-----------:|---------:|---------:|----------------:|:------------|:------------|
| ESM2-35M + LR             | cluster-disjoint |       0.794 |       0.779 |      0.789 |   0.0405 |    0.405 |           0.59  | 0.59-0.84   | 0.20-0.87   |
| ESM2-35M + LR             | random           |       0.75  |       0.759 |      0.787 |   0.2074 |    1     |         nan     | nan         | nan         |
| ESM2-150M + LR            | cluster-disjoint |       0.73  |       0.706 |      0.773 |   0.1689 |    1     |           0.575 | 0.57-0.82   | 0.16-0.86   |
| ESM2-150M + LR            | random           |       0.735 |       0.765 |      0.788 |   0.2619 |    1     |         nan     | nan         | nan         |
| CKSAAP SVM (prPred-style) | cluster-disjoint |       0.718 |       0.725 |      0.77  |   0.1929 |    1     |           0.543 | 0.54-0.78   | 0.31-0.81   |
| CKSAAP SVM (prPred-style) | random           |       0.822 |       0.828 |      0.791 |   0.014  |    0.168 |         nan     | nan         | nan         |
| ESM2-650M + LR            | cluster-disjoint |       0.616 |       0.618 |      0.777 |   0.6962 |    1     |           0.389 | 0.39-0.70   | 0.09-0.77   |
| ESM2-650M + LR            | random           |       0.819 |       0.79  |      0.796 |   0.018  |    0.198 |         nan     | nan         | nan         |
| BLAST nearest neighbour   | cluster-disjoint |       0.845 |       0.845 |      0.728 |   0.0005 |    0.007 |           0.776 | 0.78-0.87   | 0.64-0.96   |
| BLAST nearest neighbour   | random           |       0.857 |       0.831 |      0.737 |   0.001  |    0.013 |         nan     | nan         | nan         |
| Length only (LR)          | cluster-disjoint |       0.27  |       0.318 |      0.71  |   0.905  |    1     |           0.324 | 0.23-0.32   | 0.11-0.62   |
| Length only (LR)          | random           |       0.389 |       0.521 |      0.655 |   0.8651 |    1     |         nan     | nan         | nan         |
| ESM2-8M + LR              | cluster-disjoint |       0.762 |       0.716 |      0.788 |   0.1304 |    1     |           0.577 | 0.58-0.81   | 0.18-0.84   |
| ESM2-8M + LR              | random           |       0.763 |       0.759 |      0.791 |   0.1434 |    1     |         nan     | nan         | nan         |
| ESM2-150M + LR (A10)      | cluster-disjoint |       0.73  |       0.706 |      0.773 |   0.1689 |    0.507 |           0.575 | 0.57-0.82   | 0.16-0.86   |
| ESM2-150M + LR (A10)      | random           |       0.735 |       0.765 |      0.788 |   0.2619 |    0.524 |         nan     | nan         | nan         |
| ESM2-650M + LR (A10)      | cluster-disjoint |       0.616 |       0.618 |      0.777 |   0.6962 |    0.696 |           0.389 | 0.39-0.70   | 0.09-0.77   |
| ESM2-650M + LR (A10)      | random           |       0.819 |       0.79  |      0.796 |   0.018  |    0.072 |         nan     | nan         | nan         |