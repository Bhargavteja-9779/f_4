"""E3 v2 (amendment A1 item 4): subclass-matched immune (P_imm_exp) vs developmental (N_dev) receptors within LRR-RLK and LRR-RLP.
Trained on this contrast; cluster-disjoint (clu30, primary) and random 5-fold CV x 10 seeds; nested tuning; AUROC within folds,
fold-weighted. Label-permutation null: labels permuted within subclass (LRR-RLK / LRR-RLP), model refitted, 2000 permutations, seed 0
fold split; p = (1 + #null >= observed) / (1 + n); minimum detectable AUROC = 95th percentile of the null."""
import os, json, numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score
from rprot import sets, e2_cv, e2v2, models
OUT = os.path.join(sets.ROOT, "results", "runs_v2", "E3")
METHODS = ["length_lr", "rf_aacdpc", "svm_cksaap", "esm8m_lr", "esm35m_lr", "blast_nn"]
DROP_DOMINANT = os.environ.get("E3_DROP_DOMINANT") == "1"
NDEV_FAR = os.environ.get("E3_EXCLUDE_NDEV_NEAR") == "1"   # amendment A10 item 2: drop developmental receptors near an immune positive
SUF = "_dropdom" if DROP_DOMINANT else ("_ndevfar" if NDEV_FAR else "")
CKPT_EVERY = int(os.environ.get("E3_CKPT_EVERY", "25"))   # amendment A8 sensitivity: refit without the largest clu30 cluster
def subset():
    d = sets.load_benchmark(); s = d[d.matched_sub].reset_index(drop=True); s["y"] = (s.grp == "P").astype(int)
    if DROP_DOMINANT: s = s[s.clu30 != s.clu30.value_counts().idxmax()].reset_index(drop=True)
    if NDEV_FAR: near = set(json.load(open(os.path.join(sets.ROOT, "results", "audit", "ndev_near.json")))["ids"]); s = s[~s.id.isin(near)].reset_index(drop=True)
    return s
def folds(s, protocol, seed, k=5):
    from sklearn.model_selection import StratifiedKFold, StratifiedGroupKFold
    sp = StratifiedKFold(k, shuffle=True, random_state=seed).split(s, s.y) if protocol == "random" else StratifiedGroupKFold(k, shuffle=True, random_state=seed).split(s, s.y, groups=s.clu30)
    f = np.empty(len(s), int)
    for i, (_, te) in enumerate(sp): f[te] = i
    return f
def fold_auc(y, sc, f):
    num = den = 0.0
    for k in np.unique(f):
        m = f == k
        if y[m].min() != y[m].max(): w = m.sum(); num += roc_auc_score(y[m], sc[m]) * w; den += w
    return num / den if den else np.nan
def cv_scores(method, s, X, y, protocol, seed, tune=True):
    f = folds(s.assign(y=y), protocol, seed); sc = np.zeros(len(s))
    for k in range(5):
        te = f == k; tr = ~te
        dtr = s[tr].assign(y=y[tr]).reset_index(drop=True)
        cfg = models.GRIDS.get(method, [{}])[0]
        if tune and len(models.GRIDS.get(method, [{}])) > 1 and dtr.y.nunique() == 2:
            fi = folds(dtr, "random", seed + 1000, k=3); best = -1
            for c in models.GRIDS[method]:
                si = np.zeros(len(dtr))
                for j in range(3):
                    t2 = fi == j
                    if dtr.y[~t2].nunique() < 2: continue
                    si[t2] = e2_cv.fit_score(method, c, X[tr][~t2], dtr.y.values[~t2], X[tr][t2], seed, dtr[~t2], dtr[t2])
                a = roc_auc_score(dtr.y, si) if dtr.y.nunique() == 2 else 0
                if a > best: best, cfg = a, c
        sc[te] = e2_cv.fit_score(method, cfg, None if X is None else X[tr], y[tr], None if X is None else X[te], seed, dtr, s[te])
    return sc, f
def run(methods=METHODS, n_perm=2000):
    s = subset(); os.makedirs(OUT, exist_ok=True)
    meta = dict(n_pos=int(s.y.sum()), n_neg=int((1 - s.y).sum()), n_clusters=int(s.clu30.nunique()), by_arch=pd.crosstab(s.arch, s.label).to_dict())
    json.dump(meta, open(os.path.join(OUT, f"subset{SUF}.json"), "w"), indent=1)
    rng = np.random.default_rng(sets.SEED)
    if "blast_nn" in methods:   # restrict the all-vs-all table to the E3 subset once (speed)
        t = e2_cv.blast_table(); ids = set(s.id); e2_cv._BL = t[t.q.isin(ids) & t.s.isin(ids)].copy()
    for method in methods:
        X = e2_cv.feats(s, method); od = os.path.join(OUT, method); os.makedirs(od, exist_ok=True)
        res_p = os.path.join(od, f"results{SUF}.json")
        if os.path.exists(res_p): continue
        R = {}
        # checkpoint (resume within a method): ten-seed CV results, permutation null so far and the exact RNG state, so a resumed
        # run gives the same numbers as an uninterrupted one. Written every CKPT_EVERY permutations; removed when results are written.
        ck_p = os.path.join(od, f"checkpoint{SUF}.json")
        ck = json.load(open(ck_p)) if os.path.exists(ck_p) else {}
        if ck.get("rng_state") and ck.get("n_perm") == n_perm: rng.bit_generator.state = ck["rng_state"]
        else: ck = {"n_perm": n_perm, "protocols": {}}
        def save_ck():
            ck["rng_state"] = rng.bit_generator.state; tmp = ck_p + ".part"; json.dump(ck, open(tmp, "w")); os.replace(tmp, ck_p)
        for protocol in ("cluster30", "random"):
            cp = ck["protocols"].setdefault(protocol, {})
            pred_p = os.path.join(od, f"predictions_{protocol}{SUF}.csv.gz")
            if "aucs" in cp and os.path.exists(pred_p):
                aucs = cp["aucs"]; pdf = pd.read_csv(pred_p); preds = [pdf[f"seed{i}"].values for i in range(10)]
            else:
                aucs, preds = [], []
                for seed in range(10):
                    sc, f = cv_scores(method, s, X, s.y.values, protocol, seed); aucs.append(float(fold_auc(s.y.values, sc, f))); preds.append(sc)
                pd.DataFrame({"id": s.id, "y": s.y, **{f"seed{i}": p for i, p in enumerate(preds)}}).to_csv(pred_p, index=False)
                cp["aucs"] = aucs; cp["null"] = []; save_ck()
            R[protocol] = dict(fold_auroc_mean=float(np.nanmean(aucs)), fold_auroc_sd=float(np.nanstd(aucs, ddof=1)), obs_seed0=float(aucs[0]), per_seed=[float(a) for a in aucs])
            # permutation null (seed-0 split, labels permuted within subclass, no inner tuning for speed: first grid config)
            null = list(cp.get("null", []))
            for b in range(len(null), n_perm):
                yp = s.y.values.copy()
                for a in s.arch.unique():
                    m = (s.arch == a).values; yp[m] = rng.permutation(yp[m])
                scp, fp = cv_scores(method, s, X, yp, protocol, 0, tune=False); null.append(float(fold_auc(yp, scp, fp)))
                if len(null) % CKPT_EVERY == 0 or len(null) == n_perm:
                    cp["null"] = null; save_ck(); print(f"E3v2 ckpt {method} {protocol} {len(null)}/{n_perm}", flush=True)
            null = np.array(null, dtype=float); obs0 = aucs[0]
            R[protocol].update(null_mean=float(np.nanmean(null)), null_q95=float(np.nanpercentile(null, 95)), null_q05=float(np.nanpercentile(null, 5)),
                               p_perm_seed0=float((1 + np.sum(null >= obs0)) / (1 + np.sum(~np.isnan(null)))), n_perm=int(np.sum(~np.isnan(null))),
                               null=[float(v) for v in null])   # R08-5: archive the full null so p-values can be checked
            # robustness of the seed-0 observed AUROC to the cluster composition
            sc0 = preds[0]; cl = s.clu30.values; y = s.y.values
            def fw(mask):
                num = den = 0.0
                dfm=s[mask].reset_index(drop=True); ff = folds(dfm, protocol, 0, k=max(2, min(5, dfm.clu30.nunique())))
                yy = y[mask]; ss = sc0[mask]
                for k in np.unique(ff):
                    mk = ff == k
                    if yy[mk].min() != yy[mk].max(): num += roc_auc_score(yy[mk], ss[mk]) * mk.sum(); den += mk.sum()
                return num / den if den else np.nan
            jack = {}
            for c in np.unique(cl):
                m = cl != c
                try: jack[str(c)] = float(fw(m))
                except Exception: jack[str(c)] = None
            jv = [v for v in jack.values() if v is not None]
            sizes = {str(c): int((cl == c).sum()) for c in np.unique(cl)}
            dom = max(sizes, key=sizes.get)
            # cluster bootstrap CI of the seed-0 fold-weighted AUROC
            ucl = np.unique(cl); rngb = np.random.default_rng(11); bss = []
            for _ in range(2000):
                pick = rngb.choice(ucl, len(ucl)); idx = np.concatenate([np.where(cl == c)[0] for c in pick])
                dfb=s.iloc[idx].reset_index(drop=True); ff = folds(dfb, protocol, 0, k=max(2, min(5, dfb.clu30.nunique()))); yy = y[idx]; ss = sc0[idx]
                num = den = 0.0
                for k in np.unique(ff):
                    mk = ff == k
                    if yy[mk].min() != yy[mk].max(): num += roc_auc_score(yy[mk], ss[mk]) * mk.sum(); den += mk.sum()
                bss.append(num / den if den else np.nan)
            bss = np.array(bss)
            R[protocol].update(jackknife_min=float(np.nanmin(jv)), jackknife_max=float(np.nanmax(jv)),
                               drop_dominant=jack.get(dom), dominant_cluster_size=int(sizes[dom]), n_subset=int(len(s)),
                               boot_ci=[float(np.nanpercentile(bss, 2.5)), float(np.nanpercentile(bss, 97.5))])
        json.dump(R, open(res_p, "w"), indent=1)
        if os.path.exists(ck_p): os.remove(ck_p)
        print("E3v2", method, {p: {k: round(v, 3) for k, v in R[p].items() if isinstance(v, float)} for p in R}, flush=True)
if __name__ == "__main__":
    import sys; run(sys.argv[1:] or METHODS)
