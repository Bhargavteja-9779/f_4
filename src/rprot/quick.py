"""Quick mode: every code path on a small development subsample (<10 min on 4 CPU). Writes results/quick/ only."""
import os, json, time, numpy as np, pandas as pd
from rprot import sets, e2_cv, features, models, stats, prgminer_eval
def run(n_pos=40, n_gen=200, n_dev=15, seed=0):
    t0 = time.time(); out = os.path.join(sets.ROOT, "results", "quick"); os.makedirs(out, exist_ok=True)
    d = e2_cv.dev_data(); rng = np.random.default_rng(seed)
    pick = lambda g, n: list(rng.choice(d.index[d.grp == g], min(n, (d.grp == g).sum()), replace=False))
    d = d.loc[pick("P", n_pos) + pick("N_gen", n_gen) + pick("N_dev", n_dev)].reset_index(drop=True)
    p, _, _ = prgminer_eval.score(d.seq.tolist())
    res = {"prgminer_fpr_N_dev": float((p[d.grp == "N_dev"] >= .5).mean())}
    f = e2_cv.folds(d, "cluster30", seed, k=3)
    for method in ["pfam_rule", "length_lr", "rf_aacdpc", "svm_cksaap", "esm8m_lr", "dpccnn"]:
        if method == "esm8m_lr": X = features.esm_embed(d.id.tolist(), d.seq.tolist(), tag="esm8m")
        else: X = e2_cv.feats(d, method)
        s = np.zeros(len(d)); cfg = models.GRIDS.get(method, [{}])[0]
        for k in range(3):
            te = f == k; tr = (~te) & (d.grp != "N_dev").values
            if method == "dpccnn": m = models.DPCCNN(cfg, seed, max_epochs=3).fit(X[tr], d.y[tr].values); s[te] = m.score(X[te])
            else: s[te] = e2_cv.fit_score(method, cfg, None if X is None else X[tr], d.y[tr].values, None if X is None else X[te], seed, d[tr], d[te])
        res[method] = e2_cv.tier_metrics(d, s)
    pt, ci, boot = stats.cluster_boot_auc(d.y.values[d.grp != "N_dev"], {"len": d.length.values[d.grp != "N_dev"].astype(float)}, d.clu30.values[d.grp != "N_dev"], B=100)
    res["bootstrap_smoke"] = [pt, ci]; res["seconds"] = time.time() - t0
    json.dump(res, open(os.path.join(out, "quick_results.json"), "w"), indent=1, default=str); print(json.dumps(res, default=str)[:600])
