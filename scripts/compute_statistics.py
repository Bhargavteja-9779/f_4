#!/usr/bin/env python3
"""Aggregate development results (E1, E2, E3) and release results if present -> results/statistics.json, results/raw_results.csv."""
import sys, os, glob, json; sys.path.insert(0, "src")
import numpy as np, pandas as pd
from scipy.stats import wilcoxon
from sklearn.metrics import roc_auc_score
from rprot import sets, e2_cv, e3, stats
B = 2000; R = {}
d = e2_cv.dev_data().set_index("id")
# ---- E1 (dev)
e1 = pd.read_csv("results/runs/E1_prgminer/released_v0.2.0_dev/predictions_benchmark_dev.csv.gz")
e1g = e1
R["E1_dev"] = {}
for tier, mask in [("P", e1g.grp == "P"), ("N_dev", e1g.grp == "N_dev"), ("N_gen", e1g.grp == "N_gen"), ("N_gen_len", e1g.N_gen_len)]:
    k, n = int(e1g.prg_call_R[mask].sum()), int(mask.sum()); lo, hi = stats.wilson(k, n)
    R["E1_dev"][tier] = dict(called_R=k, n=n, rate=k / n, ci=[lo, hi])
from scipy.stats import fisher_exact
a = R["E1_dev"]; R["E1_dev"]["fisher_Ndev_vs_Ngen_p"] = float(fisher_exact([[a["N_dev"]["called_R"], a["N_dev"]["n"] - a["N_dev"]["called_R"]], [a["N_gen"]["called_R"], a["N_gen"]["n"] - a["N_gen"]["called_R"]]])[1])
nn = e1g[(e1g.grp == "P")]
R["E1_dev"]["P_by_arch_sensitivity"] = nn.groupby("arch").prg_call_R.mean().round(4).to_dict()
# ---- E2
rows, oof = [], {}
for f in glob.glob("results/runs/E2/*/*/*/seed_*/metrics.json"):
    m = json.load(open(f)); rows.append(m)
    p = pd.read_csv(f.replace("metrics.json", "predictions.csv.gz")).set_index("id").score
    oof.setdefault((m["method"], m["protocol"]), []).append(p)
raw = pd.DataFrame(rows)
x = d.copy(); nnP = (x.grp == "P") & (x.arch != "NLR")
def matched_auc(s): sel = nnP | (x.grp == "N_dev"); return roc_auc_score(nnP[sel], s[sel])
raw["auroc_matched_nonNLR_vs_Ndev"] = [matched_auc(pd.read_csv(f.replace("metrics.json", "predictions.csv.gz")).set_index("id").score.reindex(x.index))
                                        for f in glob.glob("results/runs/E2/*/*/*/seed_*/metrics.json")]
raw.drop(columns=["config"]).to_csv("results/raw_results.csv", index=False)
METRICS = ["auroc_N_gen", "auroc_N_gen_len", "auroc_N_dev", "auprc_N_gen", "auroc_matched_nonNLR_vs_Ndev"]
R["E2_dev"] = {}
for (m, prot), g in raw.groupby(["method", "protocol"]):
    R["E2_dev"].setdefault(m, {})[prot] = {k: dict(mean=float(g[k].mean()), sd=float(g[k].std(ddof=1)), n_seeds=int(len(g))) for k in METRICS}
# cluster-bootstrap CI on seed-averaged out-of-fold scores, per tier, cluster30 protocol; paired deltas vs svm_cksaap (prPred-style)
R["E2_dev_bootstrap"] = {}
for tier, neg in [("N_gen", x.grp == "N_gen"), ("N_gen_len", x.N_gen_len), ("N_dev", x.grp == "N_dev"), ("matched", None)]:
    if tier == "matched": pos, negm = nnP, x.grp == "N_dev"
    else: pos, negm = x.grp == "P", neg
    sel = (pos | negm).values; y = pos.values[sel].astype(int); cl = x.clu30.values[sel]
    for prot in ["random", "cluster30"]:
        sc = {m: pd.concat(v, axis=1).mean(1).reindex(x.index).values[sel] for (m, p), v in oof.items() if p == prot}
        if not sc: continue
        pt, ci, boot = stats.cluster_boot_auc(y, sc, cl, B=B, seed=1)
        ref = "svm_cksaap" if "svm_cksaap" in sc else None
        deltas = {m: stats.paired_delta(boot, m, ref, pt) for m in sc if ref and m != ref}
        adj = stats.holm({m: v["p"] for m, v in deltas.items()})
        for m in deltas: deltas[m]["p_holm"] = adj[m]
        R["E2_dev_bootstrap"][f"{tier}|{prot}"] = dict(n_pos=int(y.sum()), n_neg=int((1 - y).sum()), auroc={m: [pt[m], *ci[m]] for m in sc}, delta_vs_svm_cksaap=deltas)
# random vs cluster30 per method (Wilcoxon over seeds, Holm across methods) on auroc_N_dev
pv = {}
for m in raw.method.unique():
    a_ = raw[(raw.method == m) & (raw.protocol == "random")].sort_values("seed").auroc_N_dev.values
    b_ = raw[(raw.method == m) & (raw.protocol == "cluster30")].sort_values("seed").auroc_N_dev.values
    if len(a_) == len(b_) == 10 and np.any(a_ != b_): pv[m] = dict(delta_mean=float((b_ - a_).mean()), p=float(wilcoxon(a_, b_).pvalue))
adj = stats.holm({m: v["p"] for m, v in pv.items()})
for m in pv: pv[m]["p_holm"] = adj[m]
R["E2_protocol_effect_N_dev"] = pv
# ---- E3
r3 = []
for f in glob.glob("results/runs/E3/*/*/seed_*/metrics.json"): r3.append(json.load(open(f)))
r3 = pd.DataFrame(r3)
s3 = e3.subset(e2_cv.dev_data()).set_index("id"); R["E3_dev"] = {"n_pos": int(s3.y.sum()), "n_neg": int((1 - s3.y).sum()), "n_clusters": int(s3.clu30.nunique())}
sc3 = {}
for m in r3.method.unique():
    ps = [pd.read_csv(f).set_index("id").score for f in glob.glob(f"results/runs/E3/{m}/*/seed_*/predictions.csv.gz")]
    sc3[m] = pd.concat(ps, axis=1).mean(1).reindex(s3.index).values
pt, ci, boot = stats.cluster_boot_auc(s3.y.values, sc3, s3.clu30.values, B=B, seed=2)
R["E3_dev"]["auroc"] = {m: dict(seed_mean=float(r3[r3.method == m].auroc.mean()), seed_sd=float(r3[r3.method == m].auroc.std(ddof=1)), pooled=pt[m], ci=list(ci[m])) for m in sc3}
# ---- release (if present)
if os.path.exists("results/release/E2_locked_metrics.csv"):
    R["release_E2_locked"] = pd.read_csv("results/release/E2_locked_metrics.csv").to_dict(orient="records")
    R["release_E3_locked"] = pd.read_csv("results/release/E3_locked_metrics.csv").to_dict(orient="records")
rel = "results/runs/E1_prgminer/released_v0.2.0_release"
if os.path.exists(os.path.join(rel, "DONE")):
    lk = pd.read_csv(os.path.join(rel, "predictions_benchmark_locked.csv.gz")); R["E1_locked"] = {}
    for tier, mask in [("P", lk.grp == "P"), ("N_dev", lk.grp == "N_dev"), ("N_gen", lk.grp == "N_gen"), ("N_gen_len", lk.N_gen_len)]:
        k, n = int(lk.prg_call_R[mask].sum()), int(mask.sum()); lo, hi = stats.wilson(k, n); R["E1_locked"][tier] = dict(called_R=k, n=n, rate=k / n, ci=[lo, hi])
    allb = pd.concat([e1g, lk]); R["E1_all"] = {}
    for tier, mask in [("P", allb.grp == "P"), ("N_dev", allb.grp == "N_dev"), ("N_gen", allb.grp == "N_gen"), ("N_gen_len", allb.N_gen_len)]:
        k, n = int(allb.prg_call_R[mask].sum()), int(mask.sum()); lo, hi = stats.wilson(k, n); R["E1_all"][tier] = dict(called_R=k, n=n, rate=k / n, ci=[lo, hi])
    a_ = R["E1_all"]; R["E1_all"]["fisher_Ndev_vs_Ngen_p"] = float(fisher_exact([[a_["N_dev"]["called_R"], a_["N_dev"]["n"] - a_["N_dev"]["called_R"]], [a_["N_gen"]["called_R"], a_["N_gen"]["n"] - a_["N_gen"]["called_R"]]])[1])
    pg = pd.read_csv(os.path.join(rel, "predictions_prgdb.csv.gz")); pk = pg[pg.keep]
    k, n = int(pk.prg_call_R.sum()), len(pk); R["E1_prgdb"] = dict(called_R=k, n=n, rate=k / n, ci=list(stats.wilson(k, n)))
if os.path.exists("results/release/E4_arabidopsis.csv.gz"):
    a4 = pd.read_csv("results/release/E4_arabidopsis.csv.gz")
    R["E4"] = dict(n_genes=int(len(a4)), n_called=int(a4.prg_call_R.sum()), calls_by_arch=a4[a4.prg_call_R].arch.value_counts().to_dict(),
                   arch_counts=a4.arch.value_counts().to_dict(), sensitivity_NLR=float(a4[a4.arch == "NLR"].prg_call_R.mean()),
                   frac_calls_non_receptor=float((a4[a4.prg_call_R].arch == "none").mean()),
                   called_frac_by_arch=a4.groupby("arch").prg_call_R.mean().round(4).to_dict(),
                   n_receptor=int((a4.arch != "none").sum()), n_receptor_called=int(((a4.arch != "none") & a4.prg_call_R).sum()),
                   frac_non_receptor_called=float(a4[a4.arch == "none"].prg_call_R.mean()))
if os.path.exists("results/release/E3_locked_metrics.csv"):
    b_ = sets.load_benchmark(); sl = e3.subset(b_[b_.locked].reset_index(drop=True)).set_index("id")
    sc = {m: pd.read_csv(f"results/release/E3_{m}_locked.csv.gz").set_index("id").score.reindex(sl.index).values for m in e3.METHODS}
    pt, ci, _ = stats.cluster_boot_auc(sl.y.values, sc, sl.clu30.values, B=B, seed=3)
    R["E3_locked"] = dict(n_pos=int(sl.y.sum()), n_neg=int((1 - sl.y).sum()), n_clusters=int(sl.clu30.nunique()), auroc={m: [pt[m], *ci[m]] for m in sc})
# ---- derived scalars used in the manuscript
R["n_nonNLR_pos_dev"] = int(nnP.sum())
lm = [m for m in R["E2_dev"] if m not in ("length_lr", "pfam_rule")]
R["min_learned_auroc_N_gen_cluster30"] = min(R["E2_dev"][m]["cluster30"]["auroc_N_gen"]["mean"] for m in lm)
R["max_matched_auroc_cluster30"] = max(R["E2_dev"][m]["cluster30"]["auroc_matched_nonNLR_vs_Ndev"]["mean"] for m in R["E2_dev"] if m != "pfam_rule")
R["min_matched_auroc_cluster30"] = min(R["E2_dev"][m]["cluster30"]["auroc_matched_nonNLR_vs_Ndev"]["mean"] for m in R["E2_dev"] if m != "pfam_rule")
R["max_E3_dev_pooled"] = max(v["pooled"] for v in R["E3_dev"]["auroc"].values())
R["prgdb_kept"] = int(sets.prgdb_external(sets.load_benchmark()).keep.sum())
R["n_test_access"] = int(len(pd.read_csv("results/test_access_log.csv"))) if os.path.exists("results/test_access_log.csv") else 0
if "release_E2_locked" in R:
    rl = pd.DataFrame(R["release_E2_locked"]); learned = rl[~rl.method.isin(["pfam_rule"])]
    R["release_min_auroc_N_gen"] = float(learned.auroc_N_gen.min()); R["release_min_auroc_N_dev"] = float(learned.auroc_N_dev.min()); R["release_max_auroc_N_dev"] = float(learned.auroc_N_dev.max())
    R["release_min_prgdb_sens"] = float(learned.prgdb_sens_at_spec95_Ngen.min()); R["release_max_prgdb_sens"] = float(learned.prgdb_sens_at_spec95_Ngen.max())
json.dump(R, open("results/statistics.json", "w"), indent=1, default=float)
print(json.dumps({k: (v if k.startswith("E1") or k.startswith("E3") else "...") for k, v in R.items()}, indent=1, default=float)[:3000])
