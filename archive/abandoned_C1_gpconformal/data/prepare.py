"""Build processed datasets (data/processed/<name>.npz) from data/raw/.

Each npz holds: X (n x p float32, 0/1/2 dosages, marker-mean imputed), ids, traits, Y (n x t, NaN allowed),
groups (int, the unit of the structured split), group_kind, and for SoyNAM per-year phenotype BLUEs.
All choices here are pre-registered in experiments/PREREGISTRATION.md (marker filters, clustering k, traits).
"""
import os, json
import numpy as np, pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
RAW = os.path.join(ROOT, "data", "raw"); OUT = os.path.join(ROOT, "data", "processed")
os.makedirs(OUT, exist_ok=True)

def filter_impute(G, maf=0.05, max_na=0.20):
    """G: (n,p) float with NaN. Keep markers with NA<=max_na and MAF>=maf; impute NaN by marker mean."""
    G = np.asarray(G, dtype=np.float64)
    na = np.isnan(G).mean(0)
    mu = np.nanmean(G, 0)
    p = mu / 2.0
    keep = (na <= max_na) & (np.minimum(p, 1 - p) >= maf)
    G = G[:, keep]; mu = mu[keep]
    idx = np.where(np.isnan(G)); G[idx] = np.take(mu, idx[1])
    return G.astype(np.float32), keep

def kmeans_groups(X, k, seed=20261129, n_pc=10):
    """Genetic clusters: k-means (k pre-registered) on the first n_pc principal components of centred markers."""
    from sklearn.cluster import KMeans
    Z = X - X.mean(0)
    U, S, _ = np.linalg.svd(Z, full_matrices=False)
    pcs = U[:, :n_pc] * S[:n_pc]
    return KMeans(n_clusters=k, n_init=20, random_state=seed).fit_predict(pcs).astype(int)

# ---------------- SoyNAM ----------------
SOY_TRAITS = ["yield", "height", "R8", "size"]

def _check_adjust(dl, dc, trait):
    """Per environment: set effect = mean(check phenotype in set) - mean(check phenotype in environment); subtract."""
    c = dc[["environ", "spot", trait]].dropna()
    se = c.groupby(["environ", "spot"])[trait].mean().rename("set_mean").reset_index()
    se = se.merge(c.groupby("environ")[trait].mean().rename("env_mean").reset_index(), on="environ")
    se["eff"] = se.set_mean - se.env_mean
    out = dl.merge(se[["environ", "spot", "eff"]], on=["environ", "spot"], how="left")
    out[trait] = out[trait] - out["eff"].fillna(0.0)
    return out.drop(columns="eff")

def line_blues(df, trait, envs, lines, n_iter=50):
    """Two-way additive least squares y = mu + env + line on the given environments (alternating projections).
    Returns line effect + mu for each line in `lines` (NaN if unobserved in envs)."""
    d = df[df.environ.isin(envs)][["environ", "strain", trait]].dropna()
    d[trait] = d[trait].astype(float)
    d = d[d.strain.isin(lines)]
    if len(d) == 0: return pd.Series(np.nan, index=lines)
    env_eff = pd.Series(0.0, index=d.environ.unique())
    for _ in range(n_iter):
        line_eff = (d[trait] - d.environ.map(env_eff)).groupby(d.strain).mean()
        new_env = (d[trait] - d.strain.map(line_eff)).groupby(d.environ).mean()
        new_env -= new_env.mean()
        if np.allclose(new_env.values.astype(float), env_eff.reindex(new_env.index).values.astype(float), atol=1e-8): env_eff = new_env; break
        env_eff = new_env
    line_eff = (d[trait] - d.environ.map(env_eff)).groupby(d.strain).mean()
    return line_eff.reindex(lines)

def prepare_soynam():
    import pyreadr
    r = pyreadr.read_r(os.path.join(RAW, "SoyNAM", "data", "soynam.RData"))
    dl, dc, gen = r["data.line"].copy(), r["data.check"].copy(), r["gen.raw"].astype(float)
    for d in (dl, dc):
        for c in ("environ", "spot", "strain", "location"):
            if c in d: d[c] = d[c].astype(str)
    gen.index = gen.index.astype(str)
    dl = dl[dl.strain.isin(gen.index) & dl.family.notna()].copy()
    fam = dl.drop_duplicates("strain").set_index("strain").family.astype(int)
    lines = np.array(sorted(fam.index))
    X, keep = filter_impute(gen.loc[lines].values)
    years = sorted(dl.year.unique().astype(int))
    envs_all = sorted(dl.environ.unique())
    Y = np.full((len(lines), len(SOY_TRAITS)), np.nan, np.float32)
    Yyear = np.full((len(years), len(lines), len(SOY_TRAITS)), np.nan, np.float32)
    for j, t in enumerate(SOY_TRAITS):
        adj = _check_adjust(dl, dc, t)
        Y[:, j] = line_blues(adj, t, envs_all, lines).values
        for yi, yr in enumerate(years):
            envs = [e for e in envs_all if e.endswith(str(yr))]
            Yyear[yi, :, j] = line_blues(adj, t, envs, lines).values
    np.savez_compressed(os.path.join(OUT, "soynam.npz"), X=X, ids=lines, traits=np.array(SOY_TRAITS), Y=Y,
                        groups=fam.loc[lines].values.astype(int), group_kind="family", years=np.array(years), Yyear=Yyear,
                        markers=np.array(gen.columns)[keep])
    return dict(n=len(lines), p=X.shape[1], families=int(fam.nunique()), years=years)

# ---------------- CIMMYT wheat (BGLR) ----------------
def prepare_wheat(k=5):
    import pyreadr
    r = pyreadr.read_r(os.path.join(RAW, "BGLR", "data", "wheat.RData"))
    X = r["wheat.X"].values.astype(np.float32) * 2.0   # 0/1 DArT -> 0/2 dosage scale (inbred lines)
    Y = r["wheat.Y"].values.astype(np.float32); ids = np.array(r["wheat.Y"].index.astype(str))
    X, keep = filter_impute(X)
    g = kmeans_groups(X, k)
    np.savez_compressed(os.path.join(OUT, "wheat599.npz"), X=X, ids=ids, traits=np.array([f"GY_env{c}" for c in r["wheat.Y"].columns]), Y=Y, groups=g, group_kind=f"kmeans{k}")
    return dict(n=len(ids), p=X.shape[1], groups=np.bincount(g).tolist())

# ---------------- EasyGeSe ----------------
EGS_TRAITS = {
    "rice": ["Flowering_time_at_Arkansas", "Plant_height", "Panicle_length", "Seed_length"],
    "wheatG": None, "lentil": None, "bean": None, "pine": None,
    "maize": ["Yield_Mg_ha", "Plant_Height_cm", "Silk_DAP_days", "Grain_Moisture"],
}
def prepare_egs(sp, k=5, marker_step=1):
    Yd = pd.read_csv(os.path.join(RAW, f"egs_{sp}Y.csv"), index_col=0)
    traits = EGS_TRAITS[sp] or [c for c in Yd.columns][:4]
    traits = [t for t in traits if t in Yd.columns]
    usecols = None
    if marker_step > 1:
        hdr = open(os.path.join(RAW, f"egs_{sp}X.csv")).readline().rstrip("\n").split(",")
        usecols = [0] + list(range(1, len(hdr), marker_step))
    Xd = pd.read_csv(os.path.join(RAW, f"egs_{sp}X.csv"), index_col=0, usecols=usecols, dtype=np.float32 if usecols else None)
    ids = np.array(sorted(set(Xd.index) & set(Yd.index)))
    X, keep = filter_impute(Xd.loc[ids].values)
    Y = Yd.loc[ids, traits].values.astype(np.float32)
    if sp == "maize":   # hybrids "<inbred>/<tester>": leave-tester-out; testers with >=150 hybrids form groups, others pooled (-1, never a test group)
        tester = pd.Series(ids).str.split("/").str[1]
        big = tester.value_counts(); big = big[big >= 150].index.tolist()
        g = np.array([sorted(big).index(t) if t in big else -1 for t in tester]); kind = "tester"
    else:
        g = kmeans_groups(X, k); kind = f"kmeans{k}"
    np.savez_compressed(os.path.join(OUT, f"egs_{sp}.npz"), X=X, ids=ids, traits=np.array(traits), Y=Y, groups=g, group_kind=kind)
    return dict(n=len(ids), p=X.shape[1], traits=traits, groups=np.unique(g, return_counts=True)[1].tolist())

if __name__ == "__main__":
    import sys
    which = sys.argv[1:] or ["soynam", "wheat", "rice", "wheatG", "lentil", "bean", "pine", "maize"]
    info = {}
    for w in which:
        if w == "soynam": info[w] = prepare_soynam()
        elif w == "wheat": info[w] = prepare_wheat()
        else: info[w] = prepare_egs(w, marker_step=20 if w == "maize" else 1)
        print(w, info[w], flush=True)
    p = os.path.join(OUT, "summary.json"); old = json.load(open(p)) if os.path.exists(p) else {}
    old.update(info); json.dump(old, open(p, "w"), indent=1, default=str)
