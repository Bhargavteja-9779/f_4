#!/usr/bin/env python3
"""Amendment A10 item 2 (R07-1): developmental receptors near an immune positive (N_dev_near) and the sensitivity of E1 and E5.
N_dev_near: best BLASTp hit (by bitscore, >= 50% query and subject coverage) among immune positives (P_imm_exp, RefPlantNLR) has
>= 40% identity. Output results/audit/ndev_near.json (ids used by E3 with E3_EXCLUDE_NDEV_NEAR=1)."""
import os, sys, json, glob, pandas as pd
sys.path.insert(0, "src")
from rprot import sets, stats
b = sets.load_benchmark(); L = dict(zip(b.id, b.length)); lab = dict(zip(b.id, b.label))
t = pd.read_csv(os.path.join(sets.INT, "v2_allvsall.blastp.tsv"), sep="\t", header=None, names="q s pid len mm go qs qe ss se ev bits".split())
t = t[t.q.map(lab).eq("N_dev") & t.s.map(lab).isin(["P_imm_exp", "P_refplantnlr"])]
t = t[((t.qe - t.qs + 1) / t.q.map(L) >= 0.5) & ((t.se - t.ss + 1) / t.s.map(L) >= 0.5)]
best = t.sort_values("bits", ascending=False).drop_duplicates("q")
near = best[best.pid >= 40]; ids = sorted(near.q)
out = dict(ids=ids, n_near=len(ids), n_dev=int((b.label == "N_dev").sum()), pairs=[dict(dev=q, immune=s_, pid=float(p)) for q, s_, p in zip(near.q, near.s, near.pid)])
# (a) E1 PRGminer developmental call rate without N_dev_near
e1 = pd.read_csv("results/runs_v2/E1/predictions_benchmark_v2.csv.gz")
d = e1[(e1.grp == "N_dev") & ~e1.id.isin(ids)]; k, n = int(d.prg_call_R.sum()), int(len(d))
out["E1_ndev_far"] = dict(called_R=k, n=n, rate=k / n, ci=list(stats.wilson(k, n)))
# (c) E5 developmental share at 40% identity, not counting calls whose nearest developmental homolog is in N_dev_near
E5 = {}
for f in sorted(glob.glob("results/runs_v2/E5/*/calls_and_receptors.csv.gz")):
    c = pd.read_csv(f); c = c[c.prg_call_R.astype(bool)]; h = c[c.nn40_label != "none"]
    dev_far = int(((h.nn40_label == "N_dev") & ~h.nn40.isin(ids)).sum()); h2 = h[~((h.nn40_label == "N_dev") & h.nn40.isin(ids))]
    E5[f.split("/")[-2]] = dict(n_with_homolog=int(len(h2)), n_dev_far=dev_far, frac_dev=dev_far / len(h2) if len(h2) else None)
out["E5_dev_share_far"] = E5
crops = [v["frac_dev"] for k_, v in E5.items() if k_ != "arabidopsis" and v["frac_dev"] is not None]
out["E5_dev_share_far_crop_range"] = [min(crops), max(crops)]
json.dump(out, open("results/audit/ndev_near.json", "w"), indent=1); print(json.dumps({k_: v for k_, v in out.items() if k_ != "pairs"}, indent=1))
