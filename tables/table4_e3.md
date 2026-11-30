| method                    | protocol   |   auroc |   null_mean |   null_q95 |   p_perm |   p_holm |
|:--------------------------|:-----------|--------:|------------:|-----------:|---------:|---------:|
| ESM2-35M + LR             | cluster30  |   0.779 |       0.683 |      0.79  |    0.048 |    0.24  |
| ESM2-35M + LR             | random     |   0.759 |       0.71  |      0.799 |    0.236 |          |
| CKSAAP SVM (prPred-style) | cluster30  |   0.725 |       0.649 |      0.773 |    0.154 |    0.583 |
| CKSAAP SVM (prPred-style) | random     |   0.828 |       0.688 |      0.784 |    0.02  |          |
| BLAST nearest neighbour   | cluster30  |   0.845 |       0.577 |      0.736 |    0.005 |    0.03  |
| BLAST nearest neighbour   | random     |   0.831 |       0.604 |      0.733 |    0.005 |          |
| Length only (LR)          | cluster30  |   0.318 |       0.413 |      0.715 |    0.894 |    0.894 |
| Length only (LR)          | random     |   0.521 |       0.517 |      0.66  |    0.872 |          |
| AAC+DPC random forest     | cluster30  |   0.666 |       0.621 |      0.773 |    0.279 |    0.583 |
| AAC+DPC random forest     | random     |   0.807 |       0.686 |      0.79  |    0.025 |          |
| ESM2-8M + LR              | cluster30  |   0.716 |       0.687 |      0.799 |    0.146 |    0.583 |
| ESM2-8M + LR              | random     |   0.759 |       0.712 |      0.795 |    0.168 |          |