"""E10 (amendment A15): probabilistic calibration of the predictors, by negative tier.
Are the models confidently wrong on developmental receptors? Reliability, ECE, and 'confidently wrong' rate."""
import os, json, glob
import numpy as np, pandas as pd
from rprot import sets
OUT = os.path.join(sets.ROOT, "results", "runs_v2", "E10"); os.makedirs(OUT, exist_ok=True)
TIERS = {"generic": "N_gen", "generic_len": None, "developmental": "N_dev", "dual": "D_dual"}


def ece(p, yv, bins=10):
    edges = np.linspace(0, 1, bins + 1); e = 0.0
    for i in range(bins):
        m = (p >= edges[i]) & (p < edges[i + 1] if i < bins - 1 else p <= edges[i + 1])
        if m.sum(): e += m.mean() * abs(p[m].mean() - yv[m].mean())
    return float(e)


def minmax(x):
    x = np.asarray(x, float); return (x - x.min()) / (x.ptp() + 1e-12)


def oof_prob(method):
    """Pooled out-of-fold cluster-disjoint probabilities over seeds (min-max per seed for SVM-style scores)."""
    fs = sorted(glob.glob(f"results/runs_v2/E2/{method}/cluster30/seed_*/predictions.csv.gz"))
    if not fs: return None
    acc = None; n = 0
    prob_like = method in ("rf_aacdpc", "esm8m_lr", "esm35m_lr", "esm150m_lr", "esm650m_lr", "length_lr")
    for f in fs:
        d = pd.read_csv(f).set_index("id")["score"]
        p = d if prob_like else pd.Series(minmax(d.values), index=d.index)
        acc = p if acc is None else acc.add(p, fill_value=0); n += 1
    return (acc / n)


def run():
    d = sets.load_benchmark().set_index("id")
    out = {"models": {}}
    series = {"PRGminer": pd.read_csv("results/runs_v2/E1/predictions_benchmark_v2.csv.gz").set_index("id")["prg_p_R"]}
    for m, lab in [("rf_aacdpc", "AAC/DPC-RF"), ("esm8m_lr", "ESM2-8M"), ("esm35m_lr", "ESM2-35M")]:
        p = oof_prob(m)
        if p is not None: series[lab] = p
    pos = d.index[d.grp == "P"]
    for name, p in series.items():
        p = p.reindex(d.index).dropna()
        r = {"tiers": {}}
        for tn, grp in TIERS.items():
            idx = d.index[d.N_gen_len] if tn == "generic_len" else d.index[d.grp == grp]
            idx = [i for i in idx if i in p.index]
            if not idx: continue
            pv = p.loc[idx].values
            r["tiers"][tn] = dict(n=len(idx), mean_p=float(pv.mean()),
                                  frac_gt0p5=float((pv > 0.5).mean()), frac_gt0p9=float((pv > 0.9).mean()),
                                  ece_vs_zero=float(abs(pv.mean() - 0)))
        # reliability + ECE pooled over positives and developmental tier (the decision that matters)
        dev = [i for i in d.index[d.grp == "N_dev"] if i in p.index]; po = [i for i in pos if i in p.index]
        yy = np.r_[np.ones(len(po)), np.zeros(len(dev))]; pp = np.r_[p.loc[po].values, p.loc[dev].values]
        r["ece_pos_vs_dev"] = ece(pp, yy)
        r["reliability"] = []
        edges = np.linspace(0, 1, 11)
        for i in range(10):
            mk = (pp >= edges[i]) & (pp < edges[i + 1] if i < 9 else pp <= edges[i + 1])
            if mk.sum(): r["reliability"].append(dict(bin=float((edges[i] + edges[i + 1]) / 2), conf=float(pp[mk].mean()), acc=float(yy[mk].mean()), n=int(mk.sum())))
        out["models"][name] = r
        print(name, {k: (round(v["mean_p"], 3), round(v["frac_gt0p9"], 2)) for k, v in r["tiers"].items()}, "ECE", round(r["ece_pos_vs_dev"], 3), flush=True)
    json.dump(out, open(os.path.join(OUT, "results.json"), "w"), indent=1)
    return out


if __name__ == "__main__":
    run()
