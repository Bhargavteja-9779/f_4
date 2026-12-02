"""E2: retrained predictors under random vs cluster-disjoint CV; evaluation against N_gen, N_gen_len and N_dev tiers.
Development rows only (locked clusters excluded). N_dev rows are never used for training (held-out tier)."""
import os, json, time, hashlib, platform, subprocess
import numpy as np, pandas as pd
from sklearn.model_selection import StratifiedKFold, StratifiedGroupKFold
from sklearn.metrics import roc_auc_score, average_precision_score
from rprot import sets, features, models
OUT = os.path.join(sets.ROOT, "results", "runs", "E2")
SEEDS = list(range(10)); PROTOCOLS = ["random", "cluster30"]

def dev_data():
    b = sets.load_benchmark(); return b[~b.locked].reset_index(drop=True)

def feats(d, method):
    if method == "rf_aacdpc": return np.hstack([features.table(d.seq, "aac"), features.table(d.seq, "dpc")])
    if method == "svm_cksaap": return features.table(d.seq, "cksaap")
    if method == "dpccnn": return features.table(d.seq, "dpc")
    if method == "esm8m_lr": return features.esm_embed(d.id.tolist(), d.seq.tolist(), tag="esm8m")
    if method == "esm35m_lr": return features.esm_embed(d.id.tolist(), d.seq.tolist(), model_name="facebook/esm2_t12_35M_UR50D", tag="esm35m")
    if method == "esm150m_lr": return features.esm_embed(d.id.tolist(), d.seq.tolist(), model_name="facebook/esm2_t30_150M_UR50D", tag="esm150m")   # A10
    if method == "esm650m_lr": return features.esm_embed(d.id.tolist(), d.seq.tolist(), model_name="facebook/esm2_t33_650M_UR50D", tag="esm650m")   # A10
    if method == "length_lr": return np.log(d.length.values.astype(float))[:, None]
    return None

def folds(d, protocol, seed, k=5):
    y = d.y.values; strat = d.grp.map({"P": 0, "N_gen": 1, "N_dev": 2}).values
    if protocol == "random": sp = StratifiedKFold(k, shuffle=True, random_state=seed).split(d, strat)
    else: sp = StratifiedGroupKFold(k, shuffle=True, random_state=seed).split(d, strat, groups=d.clu30.values)
    f = np.empty(len(d), int)
    for i, (_, te) in enumerate(sp): f[te] = i
    return f

def fit_score(method, cfg, Xtr, ytr, Xte, seed, dtr=None, dte=None):
    if method == "dpccnn":
        m = models.DPCCNN(cfg, seed).fit(Xtr, ytr); return m.score(Xte)
    if method == "pfam_rule": return (dte.arch != "none").astype(float).values
    if method == "blast_nn": return blast_nn_score(dtr, dte)
    m = models.make_sklearn(method, cfg, seed).fit(Xtr, ytr); return models.sk_score(m, Xte)

_BL = None
def blast_table():
    global _BL
    if _BL is None:
        p = os.path.join(sets.INT, "dev_allvsall.blastp.tsv" if getattr(sets, "VERSION", "v1") == "v1" else "v2_allvsall.blastp.tsv")
        _BL = pd.read_csv(p, sep="\t", header=None, usecols=[0, 1, 11], names=["q", "s", "bits"])
        _BL = _BL[_BL.q != _BL.s]
    return _BL
def blast_nn_score(dtr, dte):
    t = blast_table(); t = t[t.q.isin(set(dte.id)) & t.s.isin(set(dtr.id))]
    lab = dict(zip(dtr.id, dtr.y)); t = t.assign(y=t.s.map(lab))
    pos = t[t.y == 1].groupby("q").bits.max(); neg = t[t.y == 0].groupby("q").bits.max()
    return (dte.id.map(pos).fillna(0) - dte.id.map(neg).fillna(0)).values

def tier_metrics(d, s):
    out = {}; P = d.grp == "P"
    for tier, mask in [("N_gen", d.grp == "N_gen"), ("N_gen_len", d.N_gen_len), ("N_dev", d.grp == "N_dev")]:
        sel = P | mask; out[f"auroc_{tier}"] = float(roc_auc_score(d.y[sel], s[sel]))
    sel = P | (d.grp == "N_gen"); out["auprc_N_gen"] = float(average_precision_score(d.y[sel], s[sel]))
    return out

def tune(method, d, protocol, X):
    grid = models.GRIDS.get(method, [{}])
    if len(grid) == 1: return grid[0], []
    tr = d.grp != "N_dev"; dd = d[tr].reset_index(drop=True); XX = X[tr.values]
    f = folds(dd, protocol, 0, k=3); res = []
    for cfg in grid:
        s = np.zeros(len(dd))
        for k in range(3):
            te = f == k; s[te] = fit_score(method, cfg, XX[~te], dd.y[~te].values, XX[te], 0)
        res.append((float(roc_auc_score(dd.y, s)), cfg))
    best = max(res, key=lambda r: r[0])[1]; return best, [(a, c) for a, c in res]

def run(method, protocols=PROTOCOLS, seeds=SEEDS):
    d = dev_data(); X = feats(d, method)
    for protocol in protocols:
        base = os.path.join(OUT, method, protocol); os.makedirs(base, exist_ok=True)
        cfgp = os.path.join(base, "tuning.json")
        if os.path.exists(cfgp): cfg = json.load(open(cfgp))["best"]
        else:
            t0 = time.time(); cfg, res = tune(method, d, protocol, X)
            json.dump({"best": cfg, "grid_results": res, "seconds": time.time() - t0, "protocol": "inner 3-fold, same split type, seed 0, all development training-eligible rows"}, open(cfgp, "w"), indent=1, default=str)
        chash = hashlib.sha1(json.dumps([method, protocol, cfg], sort_keys=True, default=str).encode()).hexdigest()[:10]
        for seed in seeds:
            od = os.path.join(base, chash, f"seed_{seed}")
            if os.path.exists(os.path.join(od, "DONE")): continue
            os.makedirs(od, exist_ok=True); t0 = time.time()
            f = folds(d, protocol, seed); s = np.zeros(len(d))
            for k in range(5):
                te = f == k; tr = (~te) & (d.grp != "N_dev").values
                s[te] = fit_score(method, cfg, None if X is None else X[tr], d.y[tr].values, None if X is None else X[te], seed, d[tr], d[te])
            m = tier_metrics(d, s); m.update(seconds=time.time() - t0, method=method, protocol=protocol, seed=seed, config=cfg)
            pd.DataFrame({"id": d.id, "fold": f, "score": s}).to_csv(os.path.join(od, "predictions.csv.gz"), index=False)
            json.dump(m, open(os.path.join(od, "metrics.json"), "w"), indent=1, default=str)
            open(os.path.join(od, "config.yaml"), "w").write(f"method: {method}\nprotocol: {protocol}\nseed: {seed}\nconfig: {json.dumps(cfg, default=str)}\n")
            json.dump({"python": platform.python_version(), "n_cpu": os.cpu_count(), "machine": platform.machine()}, open(os.path.join(od, "env.json"), "w"))
            open(os.path.join(od, "DONE"), "w").write("ok\n"); print(method, protocol, seed, {k: round(v, 3) for k, v in m.items() if k.startswith("au")}, flush=True)

if __name__ == "__main__":
    import sys
    args = sys.argv[1:]; seeds = SEEDS
    if "--seeds" in args: i = args.index("--seeds"); seeds = [int(x) for x in args[i + 1].split(",")]; args = args[:i] + args[i + 2:]
    for m in args: run(m, seeds=seeds)
