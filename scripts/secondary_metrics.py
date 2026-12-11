#!/usr/bin/env python3
"""Pre-registered secondary metrics (A1 item 8), computed from the SAVED seed-0 cluster-disjoint
E2 predictions (no model re-run). For the primary R-vs-generic task (positives P vs generic
negatives N_gen): MCC, sensitivity, specificity, Brier score, ECE (10 bins) and AUPRC, at each
method's natural decision threshold (0.5 for probabilistic outputs; Youden-J on the score for the
untuned non-probabilistic methods BLAST/length/pfam, reported as such). Also the external
40/60/90% identity sensitivities for the fast methods, and the RQ5 implied precision (PPV of a
proteome scan at assumed R-gene prevalences, from the benchmark sensitivity/specificity).
Outputs results/secondary_metrics.json and supplementary/tableS5_secondary_metrics.csv."""
import os, sys, json, glob
sys.path.insert(0, "src")
import numpy as np, pandas as pd
from rprot import sets
from sklearn.metrics import matthews_corrcoef, average_precision_score, brier_score_loss

d = sets.load_benchmark()
lab = dict(zip(d.id, d.grp))
PROB = {"rf_aacdpc", "svm_cksaap", "esm8m_lr", "esm35m_lr", "pfam_rule"}  # outputs in [0,1]
NAMES = {"pfam_rule": "Pfam architecture rule", "length_lr": "Length only (LR)", "rf_aacdpc": "AAC+DPC random forest",
         "svm_cksaap": "CKSAAP SVM (prPred-style)", "esm8m_lr": "ESM2-8M + LR", "esm35m_lr": "ESM2-35M + LR", "blast_nn": "BLAST nearest neighbour"}

def ece(y, p, bins=10):
    edges = np.linspace(0, 1, bins + 1); e = 0.0
    for i in range(bins):
        m = (p >= edges[i]) & (p < edges[i + 1]) if i < bins - 1 else (p >= edges[i]) & (p <= edges[i + 1])
        if m.sum(): e += m.mean() * abs(y[m].mean() - p[m].mean())
    return float(e)

rows, out = [], {}
for m in ["pfam_rule", "length_lr", "rf_aacdpc", "svm_cksaap", "esm8m_lr", "esm35m_lr", "blast_nn"]:
    df = pd.read_csv(f"results/runs_v2/E2/{m}/cluster30/seed_0/predictions.csv.gz")
    df["grp"] = df.id.map(lab)
    df = df[df.grp.isin(["P", "N_gen"])].copy()
    y = (df.grp == "P").values.astype(int); s = df.score.values.astype(float)
    auprc = float(average_precision_score(y, s))
    if m in PROB:
        thr = 0.5; p = np.clip(s, 0, 1); yhat = (s >= thr).astype(int)
        brier = float(brier_score_loss(y, p)); e = ece(y, p); thr_note = "0.5"
    else:  # non-probabilistic score: Youden-J threshold on the raw score; calibration not defined
        from sklearn.metrics import roc_curve
        fpr, tpr, t = roc_curve(y, s); j = np.argmax(tpr - fpr); thr = float(t[j]); yhat = (s >= thr).astype(int)
        brier = None; e = None; thr_note = "Youden-J (score not a probability)"
    tp = int(((yhat == 1) & (y == 1)).sum()); fn = int(((yhat == 0) & (y == 1)).sum())
    tn = int(((yhat == 0) & (y == 0)).sum()); fp = int(((yhat == 1) & (y == 0)).sum())
    sens = tp / (tp + fn) if tp + fn else float("nan"); spec = tn / (tn + fp) if tn + fp else float("nan")
    mcc = float(matthews_corrcoef(y, yhat))
    out[m] = dict(mcc=mcc, sensitivity=sens, specificity=spec, auprc=auprc, brier=brier, ece=e, threshold=thr_note, n_pos=int(y.sum()), n_neg=int((1 - y).sum()))
    rows.append(dict(method=NAMES[m], MCC=round(mcc, 3), sensitivity=round(sens, 3), specificity=round(spec, 3),
                     AUPRC=round(auprc, 3), Brier=("" if brier is None else round(brier, 3)), ECE=("" if e is None else round(e, 3)), threshold=thr_note))

# external identity-bin sensitivity: carry the already-computed 40% and 90% bins from the frozen
# single-access external run; the 60% bin was not part of that logged access and is not recomputed
# here (a second access to the external set is not taken; pre-registration item 11).
_em = json.load(open("results/release_v2/external_metrics.json"))
out["external_identity_bins"] = {"n_keep40": _em["n_keep40"], "n_keep90": _em["n_keep90"],
    "sensitivity": {m: {"keep40": _em[m]["keep40"].get("sens", _em[m]["keep40"].get("rate")),
                        "keep90": _em[m]["keep90"].get("sens", _em[m]["keep90"].get("rate"))}
                    for m in ("length_lr", "rf_aacdpc", "svm_cksaap", "esm8m_lr", "esm35m_lr", "blast_nn", "prgminer")},
    "note": "60% identity bin not reported: only one logged access to the external set was taken (pre-registration item 11)."}

# RQ5 implied precision: PPV of a proteome scan at assumed R-gene prevalence, using the benchmark
# R-vs-generic operating point of the released-style probabilistic methods (ESM2-35M as representative).
rep = out["esm35m_lr"]; sens_b, spec_b = rep["sensitivity"], rep["specificity"]
out["rq5_implied_precision"] = {"method": "esm35m_lr", "sensitivity": sens_b, "specificity": spec_b,
    "ppv_at_prevalence": {str(pi): float(sens_b * pi / (sens_b * pi + (1 - spec_b) * (1 - pi))) for pi in (0.01, 0.05, 0.10)}}

# Within-architecture subset taxonomy (matched LRR-RLK/RLP immune vs developmental receptors):
# the Arabidopsis share, reported in the Discussion limitations.
_sub = d[d.matched_sub]
_ath = _sub.organism.astype(str).str.lower().str.contains("arabidopsis thaliana")
_dev = _sub[_sub.grp == "N_dev"]
out["within_arch_taxonomy"] = {"n": int(len(_sub)), "n_arabidopsis": int(_ath.sum()),
    "frac_arabidopsis": float(_ath.mean()),
    "frac_arabidopsis_dev_only": float(_dev.organism.astype(str).str.lower().str.contains("arabidopsis thaliana").mean())}

json.dump(out, open("results/secondary_metrics.json", "w"), indent=1)
os.makedirs("supplementary", exist_ok=True)
# Table S5 = the seven-method secondary metrics, with the implied genome-scan precision rows the
# text cites (ESM2-35M operating point) appended as labelled rows in a dedicated column.
_ppv = out["rq5_implied_precision"]["ppv_at_prevalence"]
prec_rows = [dict(method=f"Implied proteome-scan precision against generic proteins at {int(round(float(pi) * 100))}% R-gene prevalence (ESM2-35M operating point)",
                  implied_scan_precision=round(float(v), 3)) for pi, v in _ppv.items()]
dfS5 = pd.concat([pd.DataFrame(rows), pd.DataFrame(prec_rows)], ignore_index=True)
dfS5.to_csv("supplementary/tableS5_secondary_metrics.csv", index=False)
print("wrote results/secondary_metrics.json and supplementary/tableS5_secondary_metrics.csv")
print(pd.DataFrame(rows).to_string(index=False))
print("RQ5 implied PPV (ESM2-35M op. point):", {k: round(v, 3) for k, v in out["rq5_implied_precision"]["ppv_at_prevalence"].items()})
