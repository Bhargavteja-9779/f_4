#!/usr/bin/env python3
"""Additional E3 descriptives requested in review (R04-3, R11-6, R11-7) -> results/audit/e3_extra.json. Descriptive, not tests.
(a) Subclass rule: AUROC of the LRR-RLP indicator (no training; direction fixed by the immune fraction per subclass in the
    whole subset, so optimistic) - the separation available from sub-architecture alone.
(b) Per-fold composition of the seed-0 cluster-disjoint split: proteins, immune, developmental and clusters per test fold.
(c) BLAST nearest-neighbour seed-0 cluster-disjoint AUROC when training subjects above an identity ceiling are masked
    (no hit at >= 90/70/50/40% identity may be used), to see how much of the signal rests on close cross-fold homologs."""
import os, sys, json, numpy as np, pandas as pd
sys.path.insert(0, "src")
from sklearn.metrics import roc_auc_score
from rprot import e3v2, sets
s = e3v2.subset(); y = s.y.values; out = {}
rlp = (s.arch == "LRR-RLP").astype(float).values
out["subclass_rule_auroc"] = float(roc_auc_score(y, rlp if s[s.arch == "LRR-RLP"].y.mean() > s[s.arch == "LRR-RLK"].y.mean() else -rlp))
f = e3v2.folds(s, "cluster30", 0)
out["folds_seed0"] = [dict(fold=int(k), n=int((f == k).sum()), immune=int(y[f == k].sum()), developmental=int((1 - y[f == k]).sum()),
                           clusters=int(s.clu30[f == k].nunique())) for k in np.unique(f)]
t = pd.read_csv(os.path.join(sets.INT, "v2_allvsall.blastp.tsv"), sep="\t", header=None, usecols=[0, 1, 2, 11], names=["q", "s", "pid", "bits"])
ids = set(s.id); t = t[(t.q != t.s) & t.q.isin(ids) & t.s.isin(ids)]
fold = dict(zip(s.id, f)); lab = dict(zip(s.id, y))
def fw(sc):
    num = den = 0.0
    for k in np.unique(f):
        m = f == k
        if y[m].min() != y[m].max(): num += roc_auc_score(y[m], sc[m]) * m.sum(); den += m.sum()
    return num / den
res = {}
for ceil in (101, 90, 70, 50, 40):
    tt = t[(t.pid < ceil) & (t.q.map(fold) != t.s.map(fold))].assign(ys=lambda d: d.s.map(lab))
    pos = tt[tt.ys == 1].groupby("q").bits.max(); neg = tt[tt.ys == 0].groupby("q").bits.max()
    sc = (s.id.map(pos).fillna(0) - s.id.map(neg).fillna(0)).values
    res["none" if ceil == 101 else f"lt{ceil}"] = dict(auroc=float(fw(sc)), frac_with_any_hit=float(s.id.isin(set(tt.q)).mean()))
out["blast_masked"] = res
json.dump(out, open("results/audit/e3_extra.json", "w"), indent=1); print(json.dumps(out, indent=1))
