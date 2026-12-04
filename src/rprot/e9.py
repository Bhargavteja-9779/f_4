"""E9 (amendment A14): positive controls for the E7 transfer framework.
Re-run the identity-capped transfer protocol with labels known to be sequence-encoded (kinase RD/non-RD, kinase
present/absent, LRR present/absent) to show the framework has power; the flat immune-function horizon is then biological."""
import os, re, json
import numpy as np, pandas as pd
from rprot import sets, e7
from rprot.e7_analysis import scores, strat_auc, plain_auc, boot, horizon
OUT = e7.OUT
RD = re.compile(r"HRD")


def kinase_envelopes():
    kin = set()
    with open(os.path.join(sets.INT, "labelled.domtbl")) as f:
        for line in f:
            if line.startswith("#"): continue
            c = line.split()
            if c[3] in ("Pkinase", "PK_Tyr_Ser-Thr"): kin.add(c[0])
    return kin


def catalytic_motif(seq):
    """RD (1) vs non-RD (0) from the H-x-D catalytic-loop motif; None if no clear HxD kinase motif."""
    m = re.findall(r"H.D[LIVMFAC]K", seq)
    if not m: return None
    return int(any(x[1] == "R" for x in m))


def labels(s):
    kin = kinase_envelopes()
    arch = s.arch.values
    out = {}
    # (1) RD vs non-RD among kinase-domain receptors
    rd = np.array([catalytic_motif(q) for q in s.seq], dtype=object)
    has_kin = np.array([i in kin for i in s.id])
    mask1 = has_kin & np.array([r is not None for r in rd])
    out["rd_vs_nonrd"] = (mask1, np.array([0 if r is None else int(r) for r in rd]))
    # (2) kinase present vs absent (all receptors)
    out["kinase_present"] = (np.ones(len(s), bool), has_kin.astype(int))
    # (3) LRR ectodomain present vs absent
    lrr = np.array(["LRR" in str(a) for a in arch])
    out["lrr_present"] = (np.ones(len(s), bool), lrr.astype(int))
    return out


def run(idmode="cov50"):
    s = e7.receptor_set()
    z = np.load(os.path.join(OUT, "identity.npz"), allow_pickle=True); ID, BIT = z["ID"], z["BIT"]
    if idmode == "anycov":   # R15-3: the strict definition was requested but never applied (output duplicated cov50)
        from rprot.e7_analysis import anycov_identity; ID = anycov_identity(s)
    E = {t: e7.embeddings(s, t) for t in ("esm650m",) if os.path.exists(os.path.join(sets.ROOT, "data", "interim", "features", f"e7_{t}.npz"))}
    arch = s.arch.values; clu = s.clu30.values
    res = {"idmode": idmode, "labels": {}}
    for lname, (mask, lab) in labels(s).items():
        sub = s[mask].reset_index(drop=True); y = lab[mask]
        if len(np.unique(y)) < 2 or min(np.bincount(y)) < 5:
            res["labels"][lname] = {"skipped": f"n_pos={int(y.sum())} n={len(y)}"}; print("skip", lname, flush=True); continue
        idx = np.where(mask)[0]
        IDs = ID[np.ix_(idx, idx)]; BITs = BIT[np.ix_(idx, idx)]; Es = {t: e[idx] for t, e in E.items()}
        a_sub, clu_sub = arch[mask], clu[mask]
        stratified = (lname == "rd_vs_nonrd")   # RD/non-RD varies within architecture; the others ARE architecture -> plain AUROC
        metric = (lambda sc, yy, ar, w=None: strat_auc(sc, yy, ar, w)) if stratified else (lambda sc, yy, ar, w=None: plain_auc(sc, yy, w))
        rows = {}
        for cap in e7.CAPS:
            S = scores(sub.assign(y=y), IDs, BITs, Es, cap)
            for m in ("blast_nn", "esm650m_knn"):
                if m not in S: continue
                au = metric(S[m], y, a_sub); lo, hi = boot(S[m], y, a_sub, clu_sub, metric)
                rows.setdefault(m, {})[str(cap)] = dict(auc=float(au), lo=lo, hi=hi, stratified=stratified)
        hz = {m: horizon(rows, m) for m in rows}
        res["labels"][lname] = dict(n=int(len(y)), n_pos=int(y.sum()), methods=rows, horizon=hz)
        print(lname, "n", len(y), "pos", int(y.sum()), "horizon", hz, flush=True)
    json.dump(res, open(os.path.join(OUT, f"e9_{idmode}.json"), "w"), indent=1)
    return res


if __name__ == "__main__":
    import sys
    for _m in (sys.argv[1:] or ["cov50", "anycov"]): run(_m)
