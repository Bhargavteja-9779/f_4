#!/usr/bin/env python3
"""Supplementary Table S2: first-version (v1) locked-test E3 AUROCs, reported as history (R04-6, R03-13).
Gives the number of immune and developmental proteins and of 30%-identity clusters, and a cluster-bootstrap percentile interval
with the number of valid resamples (resamples lacking a class are discarded and counted). With so few clusters these intervals
are not reliable and are shown only to document the first-version rule."""
import sys, glob, numpy as np, pandas as pd
sys.path.insert(0, "src")
from sklearn.metrics import roc_auc_score
from rprot import sets
NAMES = {"length_lr": "Length only (LR)", "rf_aacdpc": "AAC+DPC random forest", "svm_cksaap": "CKSAAP SVM (prPred-style)",
         "esm8m_lr": "ESM2-8M + LR", "esm35m_lr": "ESM2-35M + LR", "blast_nn": "BLAST nearest neighbour"}
cl = pd.read_csv("data/processed/v1/rprot_proteins.tsv", sep="\t").set_index("id").clu30   # v1 partition used by the v1 lock
rows = []
for m, nm in NAMES.items():
    d = pd.read_csv(f"results/release/E3_{m}_locked.csv.gz"); d["c"] = d.id.map(cl); u = d.c.unique(); rng = np.random.default_rng(0); B = 2000; a = []
    for _ in range(B):
        s = pd.concat([d[d.c == x] for x in rng.choice(u, len(u))])
        if s.y.nunique() == 2: a.append(roc_auc_score(s.y, s.score))
    rows.append(dict(method=nm, auroc=round(roc_auc_score(d.y, d.score), 3), n_immune=int(d.y.sum()), n_developmental=int((1 - d.y).sum()),
                     n_clusters=int(len(u)), boot_ci95=f"{np.percentile(a, 2.5):.3f}-{np.percentile(a, 97.5):.3f}", valid_resamples=f"{len(a)}/{B}"))
pd.DataFrame(rows).to_csv("supplementary/tableS2_e3_locked.csv", index=False); print(pd.DataFrame(rows).to_string())
