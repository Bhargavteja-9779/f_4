#!/usr/bin/env python3
"""Amendment A11 (review R08-7): E3 cluster-disjoint observed AUROC with cluster-disjoint inner tuning folds.
Identical to rprot.e3v2.cv_scores except that the inner 3-fold tuning split uses the outer protocol (cluster30 ->
StratifiedGroupKFold on 30%-identity clusters) instead of always random. Compared with the existing untuned permutation
nulls (results/runs_v2/E3/<method>/results.json). Writes results/audit/a11_inner_cluster.json."""
import os, sys, json, numpy as np
sys.path.insert(0, "src")
from sklearn.metrics import roc_auc_score
from rprot import e3v2, e2_cv, models
METHODS = ["rf_aacdpc", "svm_cksaap", "esm8m_lr", "esm35m_lr", "esm150m_lr", "esm650m_lr"]
def cv_scores_inner_same(method, s, X, y, protocol, seed):
    f = e3v2.folds(s.assign(y=y), protocol, seed); sc = np.zeros(len(s)); chosen = []
    for k in range(5):
        te = f == k; tr = ~te
        dtr = s[tr].assign(y=y[tr]).reset_index(drop=True); grid = models.GRIDS.get(method, [{}]); cfg = grid[0]
        if len(grid) > 1 and dtr.y.nunique() == 2:
            fi = e3v2.folds(dtr, protocol, seed + 1000, k=3); best = -1   # A11: same split type as the outer protocol
            for c in grid:
                si = np.zeros(len(dtr)); ok = True
                for j in range(3):
                    t2 = fi == j
                    if dtr.y[~t2].nunique() < 2 or t2.sum() == 0: ok = False; continue
                    si[t2] = e2_cv.fit_score(method, c, X[tr][~t2], dtr.y.values[~t2], X[tr][t2], seed, dtr[~t2], dtr[t2])
                a = roc_auc_score(dtr.y, si) if ok else -1
                if a > best: best, cfg = a, c
        chosen.append(cfg)
        sc[te] = e2_cv.fit_score(method, cfg, X[tr], y[tr], X[te], seed, dtr, s[te])
    return sc, f, chosen
def main(methods):
    out_p = "results/audit/a11_inner_cluster.json"
    R = json.load(open(out_p)) if os.path.exists(out_p) else {}
    s = e3v2.subset()
    for m in methods:
        if m in R: continue
        X = e2_cv.feats(s, m); aucs = []; cfgs = []
        for seed in range(10):
            sc, f, ch = cv_scores_inner_same(m, s, X, s.y.values, "cluster30", seed)
            aucs.append(float(e3v2.fold_auc(s.y.values, sc, f))); cfgs.append([str(c) for c in ch])
        old = json.load(open(f"results/runs_v2/E3/{m}/results.json"))["cluster30"]
        null = old.get("null")
        p = None if not null else float((1 + np.sum(np.array(null) >= aucs[0])) / (1 + len(null)))
        R[m] = dict(obs_seed0=aucs[0], fold_auroc_mean=float(np.mean(aucs)), fold_auroc_sd=float(np.std(aucs, ddof=1)), per_seed=aucs,
                    null_q95=old["null_q95"], exceeds_q95=bool(aucs[0] > old["null_q95"]), p_perm_vs_existing_null=p,
                    orig_obs_seed0=old["obs_seed0"], orig_fold_auroc_mean=old["fold_auroc_mean"], configs_seed0=cfgs[0])
        json.dump(R, open(out_p, "w"), indent=1); print("A11", m, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in R[m].items() if k not in ("per_seed", "configs_seed0")}, flush=True)
if __name__ == "__main__":
    main(sys.argv[1:] or METHODS)
