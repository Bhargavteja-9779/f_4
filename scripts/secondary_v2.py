#!/usr/bin/env python3
"""Secondary pre-registered analyses (PREREGISTRATION A1 item 8) -> results/secondary_v2.json and supplementary/tableS4_secondary.csv.
(a) Threshold metrics per method x protocol x tier (positives vs that tier), pooled out-of-fold scores, mean over ten seeds:
    sensitivity, specificity, MCC at the method's natural threshold (0.5 for probabilities and the domain rule; 0 for the SVM decision
    value and the BLAST bitscore difference); Brier score and ECE (10 equal-width bins) for probabilistic models only.
(b) Identity-threshold sensitivity: AUROC of the fast methods under cluster-disjoint CV at 40/60/90% identity (A1 item 8).
(c) Newcombe (hybrid score) 95% intervals for differences in PRGminer call rates between sets (E1).
(d) RQ5 implied precision of PRGminer on the Arabidopsis proteome (E4) under prevalences of 0.5%, 1% and 2% true R genes:
    upper bound = prevalence x genes x sensitivity / calls."""
import os, sys, json, glob, numpy as np, pandas as pd
sys.path.insert(0, "src")
from sklearn.metrics import matthews_corrcoef
from statsmodels.stats.proportion import confint_proportions_2indep
from rprot import sets
PROB = {"length_lr", "rf_aacdpc", "esm8m_lr", "esm35m_lr"}; THR = {"svm_cksaap": 0.0, "blast_nn": 0.0}
d = sets.load_benchmark(); P = (d.grp == "P").values
TIERS = {"N_gen": (d.grp == "N_gen").values, "N_gen_len": d.N_gen_len.values.astype(bool), "N_dev": (d.grp == "N_dev").values}
def ece(y, p, bins=10):
    e = 0.0; idx = np.minimum((p * bins).astype(int), bins - 1)
    for b in range(bins):
        m = idx == b
        if m.any(): e += m.mean() * abs(y[m].mean() - p[m].mean())
    return float(e)
rows = []
for f in sorted(glob.glob("results/runs_v2/E2/*/*/seed_*/predictions.csv.gz")):
    method, protocol, seed = f.split("/")[-4], f.split("/")[-3], int(f.split("/")[-2].split("_")[1])
    s = pd.read_csv(f).set_index("id").score.reindex(d.id).values; t = THR.get(method, 0.5)
    for tier, neg in TIERS.items():
        sel = P | neg; y = P[sel].astype(int); sc = s[sel]; yhat = (sc >= t).astype(int) if method not in THR else (sc > t).astype(int)
        r = dict(method=method, protocol=protocol, seed=seed, tier=tier, sens=float(yhat[y == 1].mean()), spec=float(1 - yhat[y == 0].mean()),
                 mcc=float(matthews_corrcoef(y, yhat)))
        if method in PROB: p = np.clip(sc, 0, 1); r.update(brier=float(np.mean((p - y) ** 2)), ece=ece(y, p))
        rows.append(r)
T = pd.DataFrame(rows)
agg = T.groupby(["method", "protocol", "tier"]).mean(numeric_only=True).drop(columns="seed").round(3).reset_index()
main = agg[agg.protocol.isin(["cluster30", "random"])]
os.makedirs("supplementary", exist_ok=True); main.to_csv("supplementary/tableS4_secondary.csv", index=False)
idsens = {}
for m in ["pfam_rule", "length_lr", "blast_nn"]:
    for prot in ["cluster30", "cluster40", "cluster60", "cluster90", "random"]:
        fs = glob.glob(f"results/runs_v2/E2/{m}/{prot}/seed_*/metrics.json")
        if fs: idsens.setdefault(m, {})[prot] = {t: float(np.mean([json.load(open(x))[f"auroc_{t}"] for x in fs])) for t in ["N_gen", "N_gen_len", "N_dev"]} | {"n_seeds": len(fs)}
S = json.load(open("results/statistics_v2.json")); E1 = S["E1"]
def nc(a, b):
    lo, hi = confint_proportions_2indep(E1[a]["called_R"], E1[a]["n"], E1[b]["called_R"], E1[b]["n"], method="newcomb", compare="diff")
    return dict(diff=E1[a]["rate"] - E1[b]["rate"], ci=[float(lo), float(hi)])
newc = {"N_dev_minus_N_gen": nc("N_dev", "N_gen"), "P_minus_N_dev": nc("P", "N_dev"), "N_dev_minus_N_gen_len": nc("N_dev", "N_gen_len")}
E4 = S["E4"]; sens = E1["P"]["rate"]
prec = {str(pi): float(min(1.0, pi * E4["n_genes"] * sens / E4["n_called"])) for pi in (0.005, 0.01, 0.02)}
out = dict(threshold_metrics=main.to_dict(orient="records"), identity_sensitivity=idsens, newcombe=newc, implied_precision_upper=prec,
           mcc_range_cluster30={t: [float(main[(main.protocol == "cluster30") & (main.tier == t)].mcc.min()), float(main[(main.protocol == "cluster30") & (main.tier == t)].mcc.max())] for t in TIERS})
json.dump(out, open("results/secondary_v2.json", "w"), indent=1); print(json.dumps({k: out[k] for k in ["identity_sensitivity", "newcombe", "implied_precision_upper", "mcc_range_cluster30"]}, indent=0)[:2500])
# V3-8: the remaining secondary outcomes, tabulated as Supplementary Table S4 (part B)
rowsB = [dict(analysis="identity_sensitivity", method=m, setting=prot, quantity=f"AUROC {t}", value=round(v[t], 3))
         for m, d in idsens.items() for prot, v in d.items() for t in ["N_gen", "N_gen_len", "N_dev"]]
rowsB += [dict(analysis="newcombe_call_rate_difference", method="prgminer", setting=k, quantity="difference [95% CI]",
               value=f"{v['diff']:.3f} [{v['ci'][0]:.3f}, {v['ci'][1]:.3f}]") for k, v in newc.items()]
rowsB += [dict(analysis="implied_precision_upper_bound", method="prgminer", setting=f"prevalence {k}", quantity="precision upper bound", value=round(v, 3)) for k, v in prec.items()]
pd.DataFrame(rowsB).to_csv("supplementary/tableS4_secondary_other.csv", index=False)
