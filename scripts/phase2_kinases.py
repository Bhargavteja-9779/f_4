#!/usr/bin/env python3
"""R01-6: (a) PRGminer Phase II class assigned to each benchmark group (developmental receptors in particular);
(b) which named, well-characterised Arabidopsis immune-signalling kinases (BIK1, PBL1, PBL2, PBL27, PBS1, RIPK, BSK1, MPK3,
MPK4, MPK6, CPK5, BAK1, SOBIR1, CERK1, LYK5) PRGminer calls R. Descriptive; the list was written after the overall
Arabidopsis call counts were known, so it illustrates rather than tests. -> results/audit/phase2_kinases.json"""
import json, pandas as pd
e1 = pd.read_csv("results/runs_v2/E1/predictions_benchmark_v2.csv.gz")
out = {"phase2_by_group": {g: e1[e1.grp == g].prg_class2.value_counts().to_dict() for g in ["P", "N_dev", "D_dual"]}}
nd = e1[e1.grp == "N_dev"]; out["N_dev_phase2_receptor_classes"] = int(nd.prg_class2.isin(["RLK", "RLP", "LECRK", "LYK"]).sum())
out["N_dev_phase2_kin"] = int((nd.prg_class2 == "KIN").sum()); out["N_dev_n"] = int(len(nd))
a = pd.read_csv("results/runs_v2/E4/arabidopsis_v2.csv.gz")
names = ["BIK1", "PBL1", "PBL2", "PBL27", "PBS1", "RIPK", "BSK1", "MPK3", "MPK4", "MPK6", "CPK5", "BAK1", "SOBIR1", "CERK1", "LYK5"]
found = {g: dict(called=bool(a[a.gene == g].prg_call_R.any()), arch=a[a.gene == g].arch.iloc[0], phase2=a[a.gene == g].prg_class2.iloc[0]) for g in names if (a.gene == g).any()}
out["immune_kinases"] = found; out["immune_kinases_n"] = len(found); out["immune_kinases_called"] = int(sum(v["called"] for v in found.values()))
json.dump(out, open("results/audit/phase2_kinases.json", "w"), indent=1); print(json.dumps(out)[:1500])
