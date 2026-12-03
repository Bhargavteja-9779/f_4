#!/usr/bin/env python3
"""v2 manuscript tables from results/statistics_v2.json -> tables/ (CSV + Markdown) and supplementary/."""
import sys, json, os, glob; sys.path.insert(0, "src")
import pandas as pd
os.makedirs("tables", exist_ok=True); os.makedirs("supplementary", exist_ok=True)
S = json.load(open("results/statistics_v2.json"))
from rprot import sets
b = sets.load_benchmark()
NAMES = {"pfam_rule": "Pfam architecture rule", "length_lr": "Length only (LR)", "rf_aacdpc": "AAC+DPC random forest",
         "svm_cksaap": "CKSAAP SVM (prPred-style)", "esm8m_lr": "ESM2-8M + LR", "esm35m_lr": "ESM2-35M + LR", "blast_nn": "BLAST nearest neighbour"}
# Table 1
t1 = b.groupby("label").agg(n=("id", "size"), median_length=("length", "median"), clusters_30=("clu30", "nunique")).reset_index()
arch = pd.crosstab(b.label, b.arch); t1 = t1.merge(arch, left_on="label", right_index=True)
t1.to_csv("tables/table1_benchmark.csv", index=False); open("tables/table1_benchmark.md", "w").write(t1.to_markdown(index=False))
# Table 2
rows = [dict(set=k, called_R=v["called_R"], n=v["n"], rate=round(v["rate"], 3), ci95=f"{v['ci'][0]:.3f}-{v['ci'][1]:.3f}") for k, v in S["E1"].items() if isinstance(v, dict) and "rate" in v]
if "external" in S: v = S["external"]["prgminer"]["keep40"]; rows.append(dict(set="PRGdb5 new (<40% id)", called_R=v["called_R"], n=v["n"], rate=round(v["rate"], 3), ci95=f"{v['ci'][0]:.3f}-{v['ci'][1]:.3f}"))
pd.DataFrame(rows).to_csv("tables/table2_prgminer.csv", index=False); open("tables/table2_prgminer.md", "w").write(pd.DataFrame(rows).to_markdown(index=False))
# Table 3
T = ["N_gen", "N_gen_len", "N_dev", "D_dual", "matched"]
rows = []
for m, prots in S["E2"].items():
    for p, mm in prots.items():
        r = dict(method=NAMES.get(m, m), protocol=p)
        for t in T: r[t] = f"{mm[t]['mean']:.3f} ± {mm[t]['sd']:.3f}" if mm[t]["n_seeds"] > 1 else f"{mm[t]['mean']:.3f}"
        rows.append(r)
t3 = pd.DataFrame(rows).sort_values(["method", "protocol"]); t3.to_csv("tables/table3_e2.csv", index=False); open("tables/table3_e2.md", "w").write(t3.to_markdown(index=False))
# Table 4 (E3) and Supplementary Table S5 (refit without dominant cluster), both protocols
def e3rows(block, full):
    rows = []
    for m, v in block["methods"].items():
        for prot, lab in (("cluster30", "cluster-disjoint"), ("random", "random")):
            if prot not in v: continue
            c = v[prot]; r = dict(method=NAMES.get(m, m), protocol=lab, obs_seed0=round(c["obs_seed0"], 3), seed_mean=round(c["fold_auroc_mean"], 3),
                null_q95=round(c["null_q95"], 3), p_perm=round(c["p_perm_seed0"], 4), p_holm=round(c.get("p_perm_holm", float("nan")), 3))
            if full and prot == "cluster30":
                r.update(drop_dominant=round(c.get("drop_dominant", float("nan")), 3), jackknife=f"{c.get('jackknife_min', float('nan')):.2f}-{c.get('jackknife_max', float('nan')):.2f}",
                         boot_ci95=f"{c['boot_ci'][0]:.2f}-{c['boot_ci'][1]:.2f}" if 'boot_ci' in c else "")
            rows.append(r)
    return pd.DataFrame(rows)
if "E3" in S:
    t = e3rows(S["E3"], True); t.to_csv("tables/table4_e3.csv", index=False); open("tables/table4_e3.md", "w").write(t.to_markdown(index=False))
if "E3_dropdom" in S:
    e3rows(S["E3_dropdom"], False).to_csv("supplementary/tableS6_e3_without_dominant_cluster.csv", index=False)
# Table 5 (E5 crop proteomes)
if "E5" in S:
    rows = []
    for sp, v in S["E5"]["species"].items():
        h = v["id40"]
        rows.append(dict(species=sp, proteome=v["proteome"], proteins=v["n_proteins"], prgminer_calls=v["n_called"],
                         nonNLR_receptor_or_kinase=f"{100*v['frac_calls_nonNLR_receptor_or_kinase']:.0f}%", NLR=f"{100*v['frac_calls_NLR']:.0f}%",
                         no_receptor_or_kinase=f"{100*v['frac_calls_none']:.0f}%", calls_with_characterised_homolog=h["n_with_homolog"],
                         nearest_developmental=h["n_dev"], nearest_immune=h["n_imm"], nearest_dual=h["n_dual"],
                         developmental_share=f"{100*h['frac_dev_among_homolog']:.0f}% ({100*h['frac_dev_ci'][0]:.0f}-{100*h['frac_dev_ci'][1]:.0f})" if h["frac_dev_among_homolog"] is not None else "",
                         dev_share_id30=f"{100*v['id30']['frac_dev_among_homolog']:.0f}%", dev_share_id60=f"{100*v['id60']['frac_dev_among_homolog']:.0f}%" if v['id60']['frac_dev_among_homolog'] is not None else ""))
    pd.DataFrame(rows).to_csv("tables/table5_crops.csv", index=False); open("tables/table5_crops.md", "w").write(pd.DataFrame(rows).to_markdown(index=False))
# Table 6 (external)
if "external" in S:
    rows = []
    for m in ["length_lr", "rf_aacdpc", "svm_cksaap", "esm8m_lr", "esm35m_lr", "blast_nn"]:
        if m in S["external"]: v = S["external"][m]["keep40"]; rows.append(dict(method=NAMES.get(m, m), sensitivity=round(v["sens"], 3), n=v["n"], ci95=f"{v['ci'][0]:.3f}-{v['ci'][1]:.3f}"))
    pd.DataFrame(rows).to_csv("tables/table6_release.csv", index=False); open("tables/table6_release.md", "w").write(pd.DataFrame(rows).to_markdown(index=False))
# Supplementary S3 hyperparameter grids, S7 bootstrap CIs
s1 = [dict(method=NAMES.get(m, m), grid=json.dumps(g)) for m, g in __import__("rprot.models", fromlist=["GRIDS"]).GRIDS.items()]
pd.DataFrame(s1).to_csv("supplementary/tableS3_grids.csv", index=False)
if "E2_boot" in S:
    rows = []
    for t, tb in S["E2_boot"].items():
        for key, a in tb["auroc"].items():
            m, prot = key.split("__"); rows.append(dict(tier=t, method=NAMES.get(m, m), protocol=prot, auroc=round(a["auroc"], 3), ci95=f"{a['ci'][0]:.3f}-{a['ci'][1]:.3f}", n_boot_dropped=a["n_dropped"]))
    pd.DataFrame(rows).to_csv("supplementary/tableS4_bootstrap.csv", index=False)
if "E3_extra" in S:   # Supplementary Table S6: E3 descriptives (subclass rule, per-fold composition, BLAST with masked hits)
    X = S["E3_extra"]; rows = [dict(analysis="subclass rule (LRR-RLP indicator)", detail="", value=round(X["subclass_rule_auroc"], 3))]
    rows += [dict(analysis="BLAST seed-0 cluster-disjoint AUROC, hits masked", detail=k, value=round(v["auroc"], 3)) for k, v in X["blast_masked"].items()]
    rows += [dict(analysis="seed-0 cluster-disjoint fold", detail=f"fold {r['fold']}", value=f"{r['n']} proteins ({r['immune']} immune, {r['developmental']} developmental), {r['clusters']} clusters") for r in X["folds_seed0"]]
    g = X.get("narrow_go")
    if g: rows.append(dict(analysis="BLAST seed-0 cluster-disjoint AUROC, positives limited to GO:0098542", detail=f"{g['n_e3_pos_narrow']} of {g['n_e3_pos']} immune", value=round(g["blast_seed0_auroc_narrow_positives"], 3)))
    pd.DataFrame(rows).to_csv("supplementary/tableS8_e3_descriptives.csv", index=False)
# Table 7 (E6 perturbation attribution; amendment A9)
if "E6" in S:
    e = S["E6"]; lab = {"orig": "Original", "dpc": "Dipeptide-preserving shuffle", "deldom": "Delete architecture domain",
                        "delctrl": "Delete non-domain control", "aa": "Single-residue shuffle"}
    rows = [dict(perturbation=lab[k], frac_called_R=round(e["call_R_frac"][k], 3),
                 frac_called_R_NLR=round(e["call_R_frac_nlr"][k], 3), mean_probability=round(e["mean_p"][k], 3))
            for k in ["orig", "dpc", "deldom", "delctrl", "aa"]]
    pd.DataFrame(rows).to_csv("tables/table7_perturbation.csv", index=False); open("tables/table7_perturbation.md", "w").write(pd.DataFrame(rows).to_markdown(index=False))
if "timing" in S:   # Supplementary Table S8: pre-registered secondary outcomes (inference time, parameters) — R06-1
    T = S["timing"]; NM = {"pfam_rule": "Pfam domain rule", "length_lr": "Length only (LR)", "blast_nn": "BLAST nearest neighbour",
          "rf_aacdpc": "AAC+DPC random forest", "svm_cksaap": "CKSAAP SVM (prPred-style)", "esm8m_lr": "ESM2-8M + LR", "esm35m_lr": "ESM2-35M + LR"}
    rows = [dict(method=NM.get(m, m), e2_cv_seconds=round(T["e2_cv_seconds"][m]["cv_seconds_mean"], 1) if m in T.get("e2_cv_seconds", {}) else "",
                 parameters=T.get("parameters", {}).get(m, "")) for m in NM]
    pd.DataFrame(rows).to_csv("supplementary/tableS9_timing.csv", index=False)
    pr = T.get("prgminer_per_proteome", {})
    rows2 = [dict(proteome=sp, n_proteins=v["n_proteins"], prgminer_seconds=round(v["seconds"], 1), seconds_per_1000=round(v["ms_per_1000"] / 1000, 2)) for sp, v in pr.items()]
    if rows2: pd.DataFrame(rows2).to_csv("supplementary/tableS9b_prgminer_proteome_time.csv", index=False)
if "E3_big" in S:   # Supplementary Table S10: larger ESM2 models in E3 (amendment A10 item 1) — R07-2
    NM = {"esm150m_lr": "ESM2-150M + LR", "esm650m_lr": "ESM2-650M + LR"}; rows = []
    for m, v in S["E3_big"]["methods"].items():
        for prot, lab in (("cluster30", "cluster-disjoint"), ("random", "random")):
            if prot not in v: continue
            c = v[prot]; dd = S["E3_big"].get("methods_dropdom", {}).get(m, {}).get("cluster30", {})
            rows.append(dict(method=NM.get(m, m), protocol=lab, obs_seed0=round(c["obs_seed0"], 3), seed_mean=round(c["fold_auroc_mean"], 3),
                             null_q95=round(c["null_q95"], 3), p_perm=round(c["p_perm_seed0"], 4), p_holm_a10=round(c.get("p_perm_holm_a10", float("nan")), 3),
                             drop_dominant=round(dd.get("obs_seed0", float("nan")), 3) if prot == "cluster30" else ""))
    pd.DataFrame(rows).to_csv("supplementary/tableS10_e3_larger_esm.csv", index=False)
print("tables written:", sorted(os.listdir("tables")))
