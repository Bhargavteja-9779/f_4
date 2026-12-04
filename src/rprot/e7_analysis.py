"""E7 analysis (amendment A12): identity-capped LOO transfer scores, architecture-stratified AUROC, cluster bootstrap, horizons.
Primary identity definition: best HSP covering >= 50% of the shorter sequence (pre-registered). Secondary (added post hoc,
stricter): identity of the best HSP of any coverage ('anycov'), so partial-domain homologs are also removed."""
import os, json, sys, warnings
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from rprot import sets, e7
warnings.filterwarnings("ignore")
OUT = e7.OUT; B = int(os.environ.get("E7_B", 2000)); RNG = np.random.default_rng(sets.SEED)


def anycov_identity(s):
    m = pd.read_csv(os.path.join(OUT, "allvsall.tsv"), sep="\t", header=None, names="q s pid len qs qe ss se ev bit".split(), dtype={"q": str, "s": str})
    ix = {i: k for k, i in enumerate(s.id)}; n = len(s); ID = np.zeros((n, n))
    for r in m.itertuples():
        a, b = ix[r.q], ix[r.s]
        if a != b and r.len >= 30: ID[a, b] = max(ID[a, b], r.pid)
    return np.maximum(ID, ID.T)


def knn(sim_row, allowed, y, k=5):
    out = []
    for c in (1, 0):
        v = np.sort(sim_row[allowed & (y == c)])[::-1][:k]
        out.append(v.mean() if len(v) else 0.0)
    return out[0] - out[1]


def scores(s, ID, BIT, E, cap):
    n = len(s); y = s.y.values; arch = s.arch.values; L = np.log(s.seq.str.len().values)
    S = {}
    Z = {t: e / np.maximum(np.linalg.norm(e, axis=1, keepdims=True), 1e-9) for t, e in E.items()}
    SIM = {t: z @ z.T for t, z in Z.items()}
    for name in ["blast_nn", "length", "nonrd"] + [f"{t}_knn" for t in E] + [f"{t}_lr" for t in E]: S[name] = np.zeros(n)
    nr = np.array([e7.nonrd(q) for q in s.seq]); S["nonrd"] = np.nan_to_num(nr, nan=0.5)
    for i in range(n):
        allowed = ID[i] < cap; allowed[i] = False
        bi = BIT[i] * allowed
        amask = allowed & (y == 1); dmask = allowed & (y == 0)
        S["blast_nn"][i] = (bi[amask].max() if amask.any() else 0) - (bi[dmask].max() if dmask.any() else 0)
        tr = allowed
        if len(np.unique(y[tr])) == 2:
            lr = LogisticRegression(C=1.0, class_weight="balanced", max_iter=2000).fit(L[tr, None], y[tr]); S["length"][i] = lr.decision_function(L[[i], None])[0]
        for t in E:
            S[f"{t}_knn"][i] = knn(SIM[t][i], allowed, y)
            if len(np.unique(y[tr])) == 2:
                m = LogisticRegression(C=0.1, class_weight="balanced", max_iter=3000).fit(Z[t][tr], y[tr]); S[f"{t}_lr"][i] = m.decision_function(Z[t][[i]])[0]
    return S


def strat_auc(sc, y, arch, w=None):
    w = np.ones(len(y)) if w is None else w; num = den = 0.0
    for a in np.unique(arch):
        m = arch == a; P = np.where(m & (y == 1))[0]; N = np.where(m & (y == 0))[0]
        if not len(P) or not len(N): continue
        d = sc[P][:, None] - sc[N][None, :]; ww = w[P][:, None] * w[N][None, :]
        num += (ww * ((d > 0) + 0.5 * (d == 0))).sum(); den += ww.sum()
    return num / den if den else np.nan


def plain_auc(sc, y, w=None):
    return strat_auc(sc, y, np.zeros(len(y)), w)


def boot(sc, y, arch, clu, fn):
    uc, inv = np.unique(clu, return_inverse=True); vals = []
    for _ in range(B):
        cnt = np.bincount(RNG.integers(0, len(uc), len(uc)), minlength=len(uc)); vals.append(fn(sc, y, arch, cnt[inv].astype(float)))
    v = np.array(vals); v = v[~np.isnan(v)]
    if len(v) == 0: return [float("nan"), float("nan")]
    return [float(np.quantile(v, .025)), float(np.quantile(v, .975))]


def horizon(rows, method, key="lo"):
    caps = sorted(e7.CAPS, reverse=True); h = None
    for c in caps:
        r = rows[method][str(c)]
        if r[key] > 0.5: h = c
        else: break
    return h


if __name__ == "__main__":
    idmode = sys.argv[1] if len(sys.argv) > 1 else "cov50"
    s = e7.receptor_set(); z = np.load(os.path.join(OUT, "identity.npz"), allow_pickle=True); BIT = z["BIT"]
    ID = z["ID"] if idmode == "cov50" else anycov_identity(s)
    FEAT = os.path.join(sets.ROOT, "data", "interim", "features")
    E = {t: e7.embeddings(s, t) for t in e7.ESM if os.path.exists(os.path.join(FEAT, f"e7_{t}.npz"))}
    for t in ("esm35m", "esm650m"):   # A12 addendum: domain-resolved embeddings
        if os.path.exists(os.path.join(FEAT, f"e7seg_{t}.npz")):
            try:
                Ee, Ek, has = e7.segment_embeddings(s, t)
                E[f"ecto{t[3:]}"] = Ee; E[f"kin{t[3:]}"] = Ek
            except KeyError: pass   # segments not fully cached yet
    if os.environ.get("E7_ONLY"): E = {k: v for k, v in E.items() if k in os.environ["E7_ONLY"].split(",")}
    y, arch, clu = s.y.values, s.arch.values, s.clu30.values
    res = {"n": int(len(s)), "n_immune": int(y.sum()), "n_clusters30": int(len(np.unique(clu))), "idmode": idmode, "esm": list(E), "methods": {}}
    allsc = {}
    for cap in e7.CAPS:
        S = scores(s, ID, BIT, E, cap)
        nref = np.array([((ID[i] < cap).sum() - 1) for i in range(len(s))])
        for mth, sc in S.items():
            allsc[(mth, cap)] = sc
            r = res["methods"].setdefault(mth, {})
            sa = strat_auc(sc, y, arch); lo, hi = boot(sc, y, arch, clu, strat_auc)
            r[str(cap)] = dict(strat_auc=float(sa), lo=lo, hi=hi, auc=float(plain_auc(sc, y)), median_refs=float(np.median(nref)))
        print(cap, {m: round(res["methods"][m][str(cap)]["strat_auc"], 3) for m in S}, flush=True)
    res["horizon"] = {m: horizon(res["methods"], m) for m in res["methods"]}
    res["max_identity_to_any"] = {"median": float(np.median(ID.max(1))), "frac_lt30": float((ID.max(1) < 30).mean())}
    tag = os.environ.get("E7_TAG", ""); json.dump(res, open(os.path.join(OUT, f"results_{idmode}{tag}.json"), "w"), indent=1)
    pd.DataFrame({f"{m}@{c}": v for (m, c), v in allsc.items()}).assign(id=s.id.values, y=y, arch=arch).to_csv(os.path.join(OUT, f"scores_{idmode}{tag}.csv.gz"), index=False)
    print("horizons", res["horizon"])
