"""E3 (RQ4, secondary): among non-NLR receptor-architecture proteins (RLK/RLP/LysM/lectin...), discriminate experimentally
immune (P_imm_exp) from experimentally developmental-only receptors (N_dev) with training on this subset; cluster-disjoint
(clu30) 5-fold CV x 10 seeds on development rows. Same fixed small grids; tuning by inner 3-fold cluster CV (seed 0)."""
import os, json, hashlib, time, numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score
from rprot import sets, e2_cv, models
OUT = os.path.join(sets.ROOT, "results", "runs", "E3")
METHODS = ["length_lr", "rf_aacdpc", "svm_cksaap", "esm8m_lr", "esm35m_lr", "blast_nn"]
def subset(d):
    m = ((d.label == "P_imm_exp") | (d.label == "N_dev")) & (d.arch != "NLR") & (d.arch != "none")
    s = d[m].reset_index(drop=True); s["y"] = (s.label == "P_imm_exp").astype(int); return s
def folds(s, seed, k=5):
    from sklearn.model_selection import StratifiedGroupKFold
    f = np.empty(len(s), int)
    for i, (_, te) in enumerate(StratifiedGroupKFold(k, shuffle=True, random_state=seed).split(s, s.y, groups=s.clu30)): f[te] = i
    return f
def run(methods=METHODS, seeds=range(10)):
    d = e2_cv.dev_data(); s = subset(d)
    print("E3 subset", s.y.value_counts().to_dict(), "clusters", s.clu30.nunique(), flush=True)
    for method in methods:
        X = e2_cv.feats(s, method); base = os.path.join(OUT, method); os.makedirs(base, exist_ok=True)
        grid = models.GRIDS.get(method, [{}]); tp = os.path.join(base, "tuning.json")
        if os.path.exists(tp): cfg = json.load(open(tp))["best"]
        elif len(grid) == 1 or method == "blast_nn": cfg = grid[0]; json.dump({"best": cfg}, open(tp, "w"))
        else:
            f = folds(s, 0, 3); res = []
            for c in grid:
                sc = np.zeros(len(s))
                for k in range(3):
                    te = f == k; sc[te] = e2_cv.fit_score(method, c, X[~te], s.y[~te].values, X[te], 0, s[~te], s[te])
                res.append((float(roc_auc_score(s.y, sc)), c))
            cfg = max(res, key=lambda r: r[0])[1]; json.dump({"best": cfg, "grid_results": res}, open(tp, "w"), indent=1, default=str)
        ch = hashlib.sha1(json.dumps([method, cfg], sort_keys=True, default=str).encode()).hexdigest()[:10]
        for seed in seeds:
            od = os.path.join(base, ch, f"seed_{seed}")
            if os.path.exists(os.path.join(od, "DONE")): continue
            os.makedirs(od, exist_ok=True); f = folds(s, seed); sc = np.zeros(len(s)); t0 = time.time()
            for k in range(5):
                te = f == k
                sc[te] = e2_cv.fit_score(method, cfg, None if X is None else X[~te], s.y[~te].values, None if X is None else X[te], seed, s[~te], s[te])
            m = dict(method=method, seed=seed, auroc=float(roc_auc_score(s.y, sc)), n_pos=int(s.y.sum()), n_neg=int((1 - s.y).sum()), seconds=time.time() - t0, config=cfg)
            pd.DataFrame({"id": s.id, "y": s.y, "fold": f, "score": sc}).to_csv(os.path.join(od, "predictions.csv.gz"), index=False)
            json.dump(m, open(os.path.join(od, "metrics.json"), "w"), indent=1, default=str); open(os.path.join(od, "DONE"), "w").write("ok\n")
            print("E3", method, seed, round(m["auroc"], 3), flush=True)
if __name__ == "__main__":
    import sys; run(sys.argv[1:] or METHODS)
