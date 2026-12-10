#!/usr/bin/env python3
"""Correct the E3 leave-one-cluster-out robustness to the RETRAIN version (cluster removed from training and evaluation),
for every method's results.json, without re-running the permutation nulls. Removes the score-level bootstrap CI (it kept the
dropped cluster in training and overstated stability). Adds loo_retrain, jackknife_min/max, drop_dominant."""
import sys, os, glob, json; sys.path.insert(0, "src")
import numpy as np
from sklearn.metrics import roc_auc_score
from rprot import e3v2, e2_cv
s = e3v2.subset(); cl = s.clu30.values; sizes = {str(c): int((cl == c).sum()) for c in np.unique(cl)}
dom = max(sizes, key=sizes.get)
# restrict BLAST all-vs-all table to the subset ids (as e3v2.run does)
_t = e2_cv.blast_table(); ids = set(s.id); e2_cv._BL = _t[_t.q.isin(ids) & _t.s.isin(ids)].copy()
def fw(method, pos, X):
    sub = s.iloc[pos].reset_index(drop=True); Xs = None if X is None else X[pos]
    sc, f = e3v2.cv_scores(method, sub, Xs, sub.y.values, "cluster30", 0, tune=False)
    num = den = 0.0
    for k in np.unique(f):
        m = f == k
        if sub.y.values[m].min() != sub.y.values[m].max(): num += roc_auc_score(sub.y.values[m], sc[m]) * m.sum(); den += m.sum()
    return num / den if den else np.nan
for rp in sorted(glob.glob("results/runs_v2/E3/*/results.json")):
    method = rp.split("/")[-2]; R = json.load(open(rp)); X = e2_cv.feats(s, method)
    loo = {c: float(fw(method, np.where(cl != c)[0], X)) for c in sizes}
    vals = [v for v in loo.values() if not np.isnan(v)]
    R["cluster30"]["loo_retrain"] = loo
    R["cluster30"]["jackknife_min"] = float(min(vals)); R["cluster30"]["jackknife_max"] = float(max(vals))
    R["cluster30"]["drop_dominant"] = loo[dom]; R["cluster30"]["dominant_cluster_size"] = sizes[dom]; R["cluster30"]["n_subset"] = len(s)
    for p in ("cluster30", "random"): R[p].pop("boot_ci", None)
    # the retrain jackknife is defined only for the cluster-disjoint protocol; drop the stale
    # in-run (rescore) jackknife keys from the random block so one definition is not mistaken for the other
    for k in ("jackknife_min", "jackknife_max", "drop_dominant", "dominant_cluster_size"): R["random"].pop(k, None)
    json.dump(R, open(rp, "w"), indent=1)
    print(method, "obs", round(R["cluster30"].get("obs_seed0", float("nan")), 3), "drop_dom", round(R["cluster30"]["drop_dominant"], 3),
          "range", round(R["cluster30"]["jackknife_min"], 2), "-", round(R["cluster30"]["jackknife_max"], 2), flush=True)
