#!/usr/bin/env python3
"""R04-3 (post hoc, descriptive; no permutation test): does the E3 separation survive (a) restriction to LRR-RLKs only and
(b) length matching? Uses the existing seed-0 out-of-fold E3 scores of each method (cluster-disjoint and random CV).
(a) fold-weighted AUROC over LRR-RLK proteins only (folds lacking a class skipped);
(b) length-matched concordance: over immune/developmental pairs in the same outer fold whose lengths differ by <= 10%,
    the fraction where the immune protein scores higher (ties 0.5) - an AUROC restricted to length-similar pairs.
-> results/audit/e3_strata.json"""
import os, sys, json, numpy as np, pandas as pd
sys.path.insert(0, "src")
from sklearn.metrics import roc_auc_score
from rprot import e3v2
s = e3v2.subset().reset_index(drop=True); L = s.length.values.astype(float); y = s.y.values; rlk = (s.arch == "LRR-RLK").values
out = {"n_rlk_immune": int((rlk & (y == 1)).sum()), "n_rlk_dev": int((rlk & (y == 0)).sum()), "methods": {}}
for meth in sorted(os.listdir("results/runs_v2/E3")):
    for prot in ["cluster30", "random"]:
        f = f"results/runs_v2/E3/{meth}/predictions_{prot}.csv.gz"
        if not os.path.exists(f) or not os.path.exists(f"results/runs_v2/E3/{meth}/results.json"): continue
        p = pd.read_csv(f).set_index("id").reindex(s.id); sc = p.seed0.values; fo = e3v2.folds(s, prot, 0)
        num = den = 0.0
        for k in np.unique(fo):
            m = (fo == k) & rlk
            if m.sum() and y[m].min() != y[m].max(): num += roc_auc_score(y[m], sc[m]) * m.sum(); den += m.sum()
        conc = []; npair = 0
        for k in np.unique(fo):
            i1 = np.where((fo == k) & (y == 1))[0]; i0 = np.where((fo == k) & (y == 0))[0]
            for i in i1:
                for j in i0:
                    if abs(L[i] - L[j]) <= 0.1 * max(L[i], L[j]):
                        conc.append(1.0 if sc[i] > sc[j] else 0.5 if sc[i] == sc[j] else 0.0)
        out["methods"].setdefault(meth, {})[prot] = dict(rlk_only_auroc=num / den if den else None, length_matched_auroc=float(np.mean(conc)) if conc else None, n_length_matched_pairs=len(conc))
json.dump(out, open("results/audit/e3_strata.json", "w"), indent=1); print(json.dumps(out, indent=0))
