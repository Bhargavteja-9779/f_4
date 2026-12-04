"""E8 (amendment A13): do embeddings organise receptors by architecture or by immune/developmental function?
Silhouette, kNN label purity, and distance-based PERMANOVA R^2 for architecture vs function, per representation."""
import os, json
import numpy as np, pandas as pd
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler
from rprot import sets, e7, features
OUT = os.path.join(sets.ROOT, "results", "runs_v2", "E8"); os.makedirs(OUT, exist_ok=True)
RNG = np.random.default_rng(sets.SEED); B = int(os.environ.get("E8_B", 2000))


def reps(s):
    R = {}
    for t in ("esm8m", "esm35m", "esm150m", "esm650m"):
        p = os.path.join(sets.ROOT, "data", "interim", "features", f"e7_{t}.npz")
        if os.path.exists(p): R[f"ESM2-{t[3:].upper()}"] = e7.embeddings(s, t)
    R["AAC+DPC"] = np.hstack([features.table(s.seq.tolist(), "aac"), features.table(s.seq.tolist(), "dpc")])
    R["CKSAAP"] = features.table(s.seq.tolist(), "cksaap")
    return R


def knn_purity(D, lab, k=5):
    n = len(lab); hit = 0
    for i in range(n):
        nn = np.argsort(D[i])[1:k + 1]
        hit += (lab[nn] == lab[i]).mean()
    return hit / n


def permanova_r2(D, lab):
    """Distance-based R^2 (fraction of squared-distance variance explained by the grouping)."""
    n = len(lab); SST = (D ** 2).sum() / (2 * n)
    SSW = 0.0
    for g in np.unique(lab):
        idx = np.where(lab == g)[0]
        if len(idx) > 1: SSW += (D[np.ix_(idx, idx)] ** 2).sum() / (2 * len(idx))
    return float(1 - SSW / SST)


def run():
    s = e7.receptor_set()
    arch = s.arch.values; func = s.y.values; clu = s.clu30.values
    out = {"n": int(len(s)), "n_immune": int(func.sum()), "reps": {}}
    for name, X in reps(s).items():
        Xs = StandardScaler().fit_transform(X)
        Xn = Xs / np.maximum(np.linalg.norm(Xs, axis=1, keepdims=True), 1e-9)
        D = 1 - Xn @ Xn.T; np.fill_diagonal(D, 0); D = np.clip(D, 0, 2)
        r = {}
        r["sil_arch"] = float(silhouette_score(D, arch, metric="precomputed"))
        r["sil_func"] = float(silhouette_score(D, func, metric="precomputed"))
        r["knn_arch"] = float(knn_purity(D, arch)); r["knn_func"] = float(knn_purity(D, func))
        r["knn_arch_base"] = float(max(np.bincount(pd.factorize(arch)[0]) / len(arch)))
        r["knn_func_base"] = float(max(func.mean(), 1 - func.mean()))
        r2a = permanova_r2(D, arch); r2f = permanova_r2(D, func)
        # permute function within clusters (null respects homology); architecture permuted freely
        pa = pf = 0
        for _ in range(B):
            la = RNG.permutation(arch)
            lf = func.copy()
            for g in np.unique(clu):
                idx = np.where(clu == g)[0]; lf[idx] = RNG.permutation(lf[idx])
            pa += permanova_r2(D, la) >= r2a; pf += permanova_r2(D, lf) >= r2f
        r["r2_arch"] = r2a; r["r2_func"] = r2f
        r["p_arch"] = (pa + 1) / (B + 1); r["p_func"] = (pf + 1) / (B + 1)
        out["reps"][name] = r
        print(name, {k: round(v, 3) for k, v in r.items()}, flush=True)
    json.dump(out, open(os.path.join(OUT, "results.json"), "w"), indent=1)
    return out


def projection():
    """PCA(50) -> t-SNE(2) of ESM2-650M for the figure."""
    from sklearn.decomposition import PCA
    from sklearn.manifold import TSNE
    s = e7.receptor_set(); X = e7.embeddings(s, "esm650m")
    Xs = StandardScaler().fit_transform(X)
    Z = PCA(n_components=min(50, Xs.shape[1]), random_state=0).fit_transform(Xs)
    Y = TSNE(n_components=2, perplexity=20, random_state=0, init="pca").fit_transform(Z)
    pd.DataFrame({"id": s.id, "arch": s.arch, "func": s.y.map({1: "immune", 0: "developmental"}),
                  "x": Y[:, 0], "y": Y[:, 1]}).to_csv(os.path.join(OUT, "projection.csv"), index=False)
    print("projection written", flush=True)


if __name__ == "__main__":
    run(); projection()
