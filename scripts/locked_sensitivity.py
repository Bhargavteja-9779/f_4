#!/usr/bin/env python3
"""Pre-registered sensitivity analysis (amendment A11): recompute the two primary results with the
first-version (v1) locked-test proteins removed, to show the conclusions do not depend on their
re-use in the v2 cross-validation pool.

E2: tier AUROCs (N_gen, N_gen_len, N_dev), seed-0 cluster-disjoint, recomputed from the SAVED E2
predictions (same fold-weighted procedure as e2v2.tier_metrics, using the saved fold column), with
and without the v1-locked proteins.
E3: within-architecture immune-vs-developmental AUROC, cluster-disjoint, 10 seeds, fold-weighted
(the exact e3v2 procedure), RETRAINED on the matched subset minus the v1-locked proteins.

Writes results/sensitivity_locked.json. No existing result is altered."""
import os, sys, json, glob
sys.path.insert(0, "src")
import numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score
from rprot import sets, e2_cv, e3v2

# ---- v1-locked id set (from committed v1 locked-test artifacts) ----
LOCKED_FILES = [
    "results/release/E2_blast_nn_locked.csv.gz",
    "results/runs/E1_prgminer/released_v0.2.0_release/predictions_benchmark_locked.csv.gz",
]
locked = set()
for f in LOCKED_FILES:
    if os.path.exists(f):
        df = pd.read_csv(f); locked |= set(df[("id" if "id" in df.columns else df.columns[0])].astype(str))

d = sets.load_benchmark(); d["id"] = d["id"].astype(str)
d["locked_v1"] = d.id.isin(locked)
out = {"n_locked_ids": len(locked), "n_locked_in_benchmark": int(d.locked_v1.sum())}

# ---- E2 tier AUROCs from saved seed-0 cluster-disjoint predictions ----
def tier_auroc(dd, s_by_id, f_by_id, tier_mask, excl_locked):
    P = (dd.grp == "P").values
    keep = ~dd.locked_v1.values if excl_locked else np.ones(len(dd), bool)
    pos = P & keep; neg = tier_mask & keep
    f = dd.id.map(f_by_id).values; s = dd.id.map(s_by_id).values
    num = den = 0.0
    for k in np.unique(f[~np.isnan(f.astype(float))]) if f.dtype == object else np.unique(f):
        m = f == k; pp, nn = pos & m, neg & m
        if pp.sum() and nn.sum():
            a = roc_auc_score(np.r_[np.ones(pp.sum()), np.zeros(nn.sum())], np.r_[s[pp], s[nn]])
            num += a * nn.sum(); den += nn.sum()
    return float(num / den) if den else None

E2_METHODS = ["pfam_rule", "length_lr", "rf_aacdpc", "svm_cksaap", "esm8m_lr", "esm35m_lr", "blast_nn"]
TIERS = {"N_gen": (d.grp == "N_gen").values, "N_gen_len": d.N_gen_len.values, "N_dev": (d.grp == "N_dev").values}
out["E2"] = {}
for m in E2_METHODS:
    p = f"results/runs_v2/E2/{m}/cluster30/seed_0/predictions.csv.gz"
    if not os.path.exists(p): continue
    pr = pd.read_csv(p); pr["id"] = pr["id"].astype(str)
    s_by_id = dict(zip(pr.id, pr.score)); f_by_id = dict(zip(pr.id, pr.fold))
    dd = d[d.id.isin(s_by_id)].copy()
    rec = {}
    for t, mask in TIERS.items():
        mm = mask[d.id.isin(s_by_id).values]
        rec[t] = {"full": tier_auroc(dd, s_by_id, f_by_id, mm, False),
                  "excl_locked": tier_auroc(dd, s_by_id, f_by_id, mm, True)}
    out["E2"][m] = rec

# ---- E3 retrained on the matched subset minus v1-locked ----
def e3_auroc_mean(s):
    """Replicate e3v2 cluster-disjoint 10-seed fold-weighted AUROC for every method on subset s."""
    res = {}
    ids = set(s.id)
    bl = e2_cv.blast_table(); e2_cv._BL = bl[bl.q.isin(ids) & bl.s.isin(ids)].copy()
    for method in e3v2.METHODS:
        X = e2_cv.feats(s, method)
        aucs = []
        for seed in range(10):
            sc, f = e3v2.cv_scores(method, s, X, s.y.values, "cluster30", seed)
            aucs.append(e3v2.fold_auc(s.y.values, sc, f))
        res[method] = {"mean": float(np.nanmean(aucs)), "sd": float(np.nanstd(aucs, ddof=1)),
                       "seed0": float(aucs[0]), "n_clusters": int(s.clu30.nunique()),
                       "n_pos": int(s.y.sum()), "n_neg": int((1 - s.y).sum())}
    return res

sub = e3v2.subset(); sub["id"] = sub["id"].astype(str)
sub_excl = sub[~sub.id.isin(locked)].reset_index(drop=True)
out["E3_n_subset_full"] = int(len(sub)); out["E3_n_subset_excl"] = int(len(sub_excl))
out["E3_n_locked_in_subset"] = int(sub.id.isin(locked).sum())
out["E3"] = {"full_resaved": e3_auroc_mean(sub.reset_index(drop=True)),
             "excl_locked": e3_auroc_mean(sub_excl)}

json.dump(out, open("results/sensitivity_locked.json", "w"), indent=1)

# Supplementary Table S6 (the sensitivity side-by-side)
os.makedirs("supplementary", exist_ok=True)
s6 = []
for m in e3v2.METHODS:
    s6.append(dict(analysis="E3 within-architecture (cluster-disjoint mean AUROC)", method=m,
                   full=round(out["E3"]["full_resaved"][m]["mean"], 3), excl_v1locked=round(out["E3"]["excl_locked"][m]["mean"], 3)))
for m in ["pfam_rule", "length_lr", "esm35m_lr"]:
    for t in ("N_gen", "N_dev"):
        r = out["E2"][m][t]; s6.append(dict(analysis=f"E2 tier AUROC vs {t} (seed-0 cluster-disjoint)", method=m,
                                             full=round(r["full"], 3), excl_v1locked=round(r["excl_locked"], 3)))
pd.DataFrame(s6).to_csv("supplementary/tableS6_locked_sensitivity.csv", index=False)
print("wrote results/sensitivity_locked.json and supplementary/tableS6_locked_sensitivity.csv")
print("locked in benchmark:", out["n_locked_in_benchmark"], "| in E3 subset:", out["E3_n_locked_in_subset"])
print("E2 (full -> excl_locked):")
for m in ["pfam_rule", "length_lr", "esm35m_lr"]:
    r = out["E2"][m]; print(" ", m, {t: (round(r[t]['full'],3), round(r[t]['excl_locked'],3)) for t in r})
print("E3 cluster-disjoint mean AUROC (full_resaved -> excl_locked):")
for m in e3v2.METHODS:
    print(" ", m, round(out["E3"]["full_resaved"][m]["mean"],3), "->", round(out["E3"]["excl_locked"][m]["mean"],3))
