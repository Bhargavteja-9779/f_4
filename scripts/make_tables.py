#!/usr/bin/env python3
"""All manuscript tables from results/ (CSV + Markdown) -> tables/."""
import sys, json, os; sys.path.insert(0, "src")
import pandas as pd
os.makedirs("tables", exist_ok=True)
S = json.load(open("results/statistics.json"))
from rprot import sets
b = sets.load_benchmark()
# Table 1: benchmark composition
t1 = b.groupby(["label"]).agg(n=("id", "size"), median_length=("length", "median"), clusters_30=("clu30", "nunique"), locked=("locked", "sum")).reset_index()
arch = pd.crosstab(b.label, b.arch); t1 = t1.merge(arch, left_on="label", right_index=True)
t1.to_csv("tables/table1_benchmark.csv", index=False); open("tables/table1_benchmark.md", "w").write(t1.to_markdown(index=False))
# Table 2: E1
e1 = S.get("E1_release_all", S["E1_dev"])
rows = [dict(set=k, called_R=v["called_R"], n=v["n"], rate=round(v["rate"], 3), ci95=f"{v['ci'][0]:.3f}-{v['ci'][1]:.3f}") for k, v in S["E1_dev"].items() if isinstance(v, dict) and "n" in v]
t2 = pd.DataFrame(rows); t2.to_csv("tables/table2_prgminer_dev.csv", index=False); open("tables/table2_prgminer_dev.md", "w").write(t2.to_markdown(index=False))
# Table 3: E2 seed means
NAMES = {"pfam_rule": "Pfam architecture rule", "length_lr": "Length only (LR)", "rf_aacdpc": "AAC+DPC random forest", "svm_cksaap": "CKSAAP SVM (prPred-style)",
         "esm8m_lr": "ESM2-8M + LR", "esm35m_lr": "ESM2-35M + LR", "blast_nn": "BLAST nearest neighbour", "dpccnn": "DPC-CNN (PRGminer architecture, retrained)"}
rows = []
for m, prots in S["E2_dev"].items():
    for p, mm in prots.items():
        r = dict(method=NAMES.get(m, m), protocol=p, seeds=mm["auroc_N_gen"]["n_seeds"])
        for k in ["auroc_N_gen", "auroc_N_gen_len", "auroc_N_dev", "auroc_matched_nonNLR_vs_Ndev"]:
            r[k] = f"{mm[k]['mean']:.3f} ± {mm[k]['sd']:.3f}" if mm[k]["n_seeds"] > 1 else f"{mm[k]['mean']:.3f}"
        rows.append(r)
t3 = pd.DataFrame(rows).sort_values(["method", "protocol"]); t3.to_csv("tables/table3_e2.csv", index=False); open("tables/table3_e2.md", "w").write(t3.to_markdown(index=False))
# Table 4: E3
rows = [dict(method=NAMES.get(m, m), seed_mean=f"{v['seed_mean']:.3f} ± {v['seed_sd']:.3f}", pooled_auroc=round(v["pooled"], 3), ci95=f"{v['ci'][0]:.3f}-{v['ci'][1]:.3f}") for m, v in S["E3_dev"]["auroc"].items()]
t4 = pd.DataFrame(rows); t4.to_csv("tables/table4_e3.csv", index=False); open("tables/table4_e3.md", "w").write(t4.to_markdown(index=False))
if "release_E2_locked" in S:
    t5 = pd.DataFrame(S["release_E2_locked"]); t5["method"] = t5.method.map(lambda m: NAMES.get(m, m))
    t5.round(3).to_csv("tables/table5_release.csv", index=False); open("tables/table5_release.md", "w").write(t5.round(3).to_markdown(index=False))
print("tables written:", sorted(os.listdir("tables")))
