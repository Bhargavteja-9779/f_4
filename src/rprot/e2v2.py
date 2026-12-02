"""E2 v2 (amendments A1-A3): all labelled proteins; cluster-disjoint (primary) and random 5-fold CV x 10 seeds; nested tuning;
tier AUROCs computed within each outer fold (both classes present) and fold-weighted; N_dev and D_dual never trained."""
import os, json, time, hashlib, platform
import numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score, average_precision_score, matthews_corrcoef, brier_score_loss
from rprot import sets, e2_cv, models
OUT = os.path.join(sets.ROOT, "results", "runs_v2", "E2")
TIERS = {"N_gen": lambda d: d.grp == "N_gen", "N_gen_len": lambda d: d.N_gen_len, "N_dev": lambda d: d.grp == "N_dev", "D_dual": lambda d: d.grp == "D_dual"}

def data():
    return sets.load_benchmark()

def folds(d, protocol, seed, k=5):
    from sklearn.model_selection import StratifiedKFold, StratifiedGroupKFold
    strat = d.grp.map({"P": 0, "N_gen": 1, "N_dev": 2, "D_dual": 3}).values
    sp = (StratifiedKFold(k, shuffle=True, random_state=seed).split(d, strat) if protocol == "random"
          else StratifiedGroupKFold(k, shuffle=True, random_state=seed).split(d, strat, groups=d["clu" + protocol[len("cluster"):]].values))   # cluster30 (primary) or cluster40/60/90 (A1 item 8 sensitivity)
    f = np.empty(len(d), int)
    for i, (_, te) in enumerate(sp): f[te] = i
    return f

def inner_tune(method, d_tr, X_tr, protocol, seed):
    grid = models.GRIDS.get(method, [{}])
    if len(grid) == 1: return grid[0]
    f = folds(d_tr.reset_index(drop=True), protocol, seed + 1000, k=3); best, bc = -1, None
    for cfg in grid:
        s = np.zeros(len(d_tr))
        for k in range(3):
            te = f == k
            s[te] = e2_cv.fit_score(method, cfg, X_tr[~te], d_tr.y.values[~te], X_tr[te], seed, d_tr[~te], d_tr[te])
        a = roc_auc_score(d_tr.y, s)
        if a > best: best, bc = a, cfg
    return bc

def tier_metrics(d, s, f):
    out = {}
    P = (d.grp == "P").values
    for t, fn in list(TIERS.items()) + [("matched", None)]:
        if t == "matched": pos = (d.matched_sub & (d.grp == "P")).values; neg = (d.matched_sub & (d.grp == "N_dev")).values
        else: pos, neg = P, fn(d).values
        num = den = 0.0
        for k in np.unique(f):
            m = f == k; pp, nn = pos & m, neg & m
            if pp.sum() and nn.sum():
                a = roc_auc_score(np.r_[np.ones(pp.sum()), np.zeros(nn.sum())], np.r_[s[pp], s[nn]]); w = nn.sum()
                num += a * w; den += w
        out[f"auroc_{t}"] = float(num / den) if den else None
        out[f"n_folds_{t}"] = int(sum(1 for k in np.unique(f) if (pos & (f == k)).sum() and (neg & (f == k)).sum()))
    sel = P | (d.grp == "N_gen").values
    out["auprc_N_gen"] = float(average_precision_score(d.y[sel], s[sel]))
    return out

def run(method, protocols=("cluster30", "random"), seeds=range(10)):
    d = data(); X = e2_cv.feats(d, method)
    for protocol in protocols:
        for seed in seeds:
            od = os.path.join(OUT, method, protocol, f"seed_{seed}")
            if os.path.exists(os.path.join(od, "DONE")): continue
            os.makedirs(od, exist_ok=True); t0 = time.time(); f = folds(d, protocol, seed); s = np.zeros(len(d)); cfgs = []
            rng = np.random.default_rng(sets.SEED)
            for k in range(5):
                te = f == k; tr = (~te) & d.grp.isin(["P", "N_gen"]).values
                tri = np.where(tr)[0]
                if method == "svm_cksaap":                       # amendment A5: cap N_gen training at 2000
                    gen = tri[(d.grp.values[tri] == "N_gen")]; pos = tri[(d.grp.values[tri] == "P")]
                    if len(gen) > 2000: gen = rng.choice(gen, 2000, replace=False)
                    tri = np.sort(np.concatenate([pos, gen]))
                dtr = d.iloc[tri].reset_index(drop=True); Xtr = None if X is None else X[tri]
                cfg = inner_tune(method, dtr, Xtr, protocol, seed) if X is not None else {}
                cfgs.append(cfg)
                s[te] = e2_cv.fit_score(method, cfg, Xtr, dtr.y.values, None if X is None else X[te], seed, dtr, d[te])
            m = tier_metrics(d, s, f); m.update(method=method, protocol=protocol, seed=seed, seconds=time.time() - t0, configs=cfgs)
            pd.DataFrame({"id": d.id, "fold": f, "score": s}).to_csv(os.path.join(od, "predictions.csv.gz"), index=False)
            json.dump(m, open(os.path.join(od, "metrics.json"), "w"), indent=1, default=str)
            json.dump({"python": platform.python_version(), "n_cpu": os.cpu_count()}, open(os.path.join(od, "env.json"), "w"))
            open(os.path.join(od, "DONE"), "w").write("ok\n")
            print(method, protocol, seed, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in m.items() if k.startswith("auroc")}, flush=True)

if __name__ == "__main__":
    import sys
    for m in sys.argv[1:]: run(m)
