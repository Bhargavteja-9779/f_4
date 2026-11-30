#!/usr/bin/env python3
"""All manuscript figures from results/ -> figures/ (TIFF 300 dpi + PNG preview). Okabe-Ito colour-blind-safe palette."""
import sys, json, os, glob; sys.path.insert(0, "src")
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from rprot import sets, e2_cv
os.makedirs("figures", exist_ok=True)
plt.rcParams.update({"font.size": 8, "font.family": "DejaVu Sans", "axes.spines.top": False, "axes.spines.right": False})
OI = ["#0072B2", "#E69F00", "#009E73", "#D55E00", "#CC79A7", "#56B4E9", "#F0E442", "#000000"]
S = json.load(open("results/statistics.json"))
def save(fig, name):
    fig.savefig(f"figures/{name}.tiff", dpi=300, bbox_inches="tight", pil_kwargs={"compression": "tiff_lzw"}); fig.savefig(f"figures/{name}.png", dpi=150, bbox_inches="tight"); plt.close(fig)
# Fig 1: design overview (schematic)
fig, ax = plt.subplots(figsize=(7.1, 2.6)); ax.axis("off")
boxes = [(0.01, "Positives\nRefPlantNLR (validated NLRs)\n+ Swiss-Prot receptors with\nexperimental immunity GO"),
         (0.26, "Negative tiers\nN_gen: generic plant proteins\nN_gen_len: length-matched\nN_dev: developmental receptors\n(same architecture)"),
         (0.51, "Protocols\nrandom 5-fold vs\ncluster-disjoint (30% identity)\n10 seeds; locked test clusters;\nPRGdb external"),
         (0.76, "Predictors\nreleased PRGminer; DPC-CNN;\nCKSAAP-SVM; AAC/DPC-RF;\nESM2 + LR; BLAST-NN;\nPfam rule; length")]
for x, t in boxes:
    ax.add_patch(plt.Rectangle((x, 0.1), 0.23, 0.8, fill=False, lw=1)); ax.text(x + 0.115, 0.5, t, ha="center", va="center", fontsize=7)
for x in (0.24, 0.49, 0.74): ax.annotate("", (x + 0.02, 0.5), (x, 0.5), arrowprops=dict(arrowstyle="->"))
save(fig, "fig1_design")
# Fig 2: released PRGminer call rate by set (dev; release sets appended if present)
e1 = S.get("E1_all", S["E1_dev"]); keys = [k for k in ["P", "N_dev", "N_gen", "N_gen_len"] if k in e1]
lab = {"P": "Immune receptors\n(positives)", "N_dev": "Developmental\nreceptors", "N_gen": "Generic\nproteins", "N_gen_len": "Length-matched\ngeneric"}
fig, ax = plt.subplots(figsize=(3.4, 2.6)); r = [e1[k]["rate"] for k in keys]; lo = [max(0, e1[k]["rate"] - e1[k]["ci"][0]) for k in keys]; hi = [max(0, e1[k]["ci"][1] - e1[k]["rate"]) for k in keys]
ax.bar(range(len(keys)), r, yerr=[lo, hi], color=[OI[2], OI[3], OI[0], OI[5]], capsize=3)
for i, k in enumerate(keys): ax.text(i, r[i] + 0.04, f"{e1[k]['called_R']}/{e1[k]['n']}", ha="center", fontsize=7)
ax.set_xticks(range(len(keys))); ax.set_xticklabels([lab[k] for k in keys], fontsize=7); ax.set_ylabel("Fraction called R gene by PRGminer"); ax.set_ylim(0, 1.15)
save(fig, "fig2_prgminer")
# Fig 3: E2 AUROC by tier, random vs cluster30
E2 = S["E2_dev"]; methods = [m for m in ["length_lr", "pfam_rule", "rf_aacdpc", "svm_cksaap", "dpccnn", "blast_nn", "esm8m_lr", "esm35m_lr"] if m in E2]
short = {"length_lr": "Length", "pfam_rule": "Pfam rule", "rf_aacdpc": "AAC/DPC-RF", "svm_cksaap": "CKSAAP-SVM", "dpccnn": "DPC-CNN*", "blast_nn": "BLAST-NN", "esm8m_lr": "ESM2-8M", "esm35m_lr": "ESM2-35M"}
tiers = [("auroc_N_gen", "(A) Positives vs\ngeneric proteins"), ("auroc_N_gen_len", "(B) Positives vs\nlength-matched generic"), ("auroc_N_dev", "(C) Positives vs\ndevelopmental receptors"), ("auroc_matched_nonNLR_vs_Ndev", "(D) Non-NLR immune vs\ndevelopmental receptors")]
fig, axs = plt.subplots(1, 4, figsize=(7.1, 3.0), sharey=True)
for ax, (k, t) in zip(axs, tiers):
    for j, (p, c, off) in enumerate([("random", OI[0], -0.18), ("cluster30", OI[3], 0.18)]):
        y = [E2[m][p][k]["mean"] if p in E2[m] else np.nan for m in methods]; e = [E2[m][p][k]["sd"] if p in E2[m] and E2[m][p][k]["n_seeds"] > 1 else 0 for m in methods]
        ax.barh(np.arange(len(methods)) + off, y, height=0.34, xerr=e, color=c, label="random CV" if p == "random" else "cluster-disjoint CV (30%)")
    ax.axvline(0.5, ls=":", c="k", lw=0.8); ax.set_xlim(0, 1.02); ax.set_title(t, fontsize=7); ax.set_xlabel("AUROC")
axs[0].set_yticks(range(len(methods))); axs[0].set_yticklabels([short[m] for m in methods]); h, l = axs[0].get_legend_handles_labels(); fig.legend(h, l, loc="lower center", ncol=2, fontsize=7, frameon=False, bbox_to_anchor=(0.5, -0.06)); fig.tight_layout()
save(fig, "fig3_e2_auroc")
# Fig 4: length distributions
b = sets.load_benchmark(); fig, ax = plt.subplots(figsize=(3.4, 2.4))
for g, c, l in [("P", OI[2], "Immune receptors"), ("N_dev", OI[3], "Developmental receptors"), ("N_gen", OI[0], "Generic proteins")]:
    ax.hist(np.log10(b.length[b.grp == g]), bins=40, density=True, histtype="step", color=c, label=l, lw=1.2)
ax.set_xlabel("Protein length (log10 aa)"); ax.set_ylabel("Density"); ax.legend(fontsize=6, frameon=False); save(fig, "fig4_length")
# Fig 5: E3 immune vs developmental receptors (pooled AUROC with cluster-bootstrap CI)
E3 = S["E3_dev"]["auroc"]; ms = list(E3)
fig, ax = plt.subplots(figsize=(3.4, 2.4))
for i, m in enumerate(ms):
    v = E3[m]; ax.errorbar(v["pooled"], i, xerr=[[v["pooled"] - v["ci"][0]], [v["ci"][1] - v["pooled"]]], fmt="o", color=OI[i % 8], capsize=3)
ax.axvline(0.5, ls=":", c="k"); ax.set_yticks(range(len(ms))); ax.set_yticklabels([short.get(m, m) for m in ms]); ax.set_xlabel("AUROC (95% cluster-bootstrap CI)"); ax.set_xlim(0, 1)
ax.set_title(f"Immune ({S['E3_dev']['n_pos']}) vs developmental ({S['E3_dev']['n_neg']}) receptors", fontsize=7); save(fig, "fig5_e3")
# Fig 6: Arabidopsis proteome (release only)
if "E4" in S:
    a = S["E4"]; cats = sorted(a["arch_counts"], key=lambda c: -a["arch_counts"][c])
    lab6 = {"none": "No receptor architecture"}
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.1, 2.6))
    fr = [a["called_frac_by_arch"].get(c, 0) for c in cats]
    ax1.barh(range(len(cats)), fr, color=[OI[0] if c != "none" else OI[7] for c in cats])
    for i_, c in enumerate(cats): ax1.text(1.02, i_, f"{a['calls_by_arch'].get(c, 0)}/{a['arch_counts'][c]}", va="center", fontsize=6)
    ax1.set_yticks(range(len(cats))); ax1.set_yticklabels([lab6.get(c, c) for c in cats], fontsize=7); ax1.set_xlim(0, 1.3); ax1.set_xticks([0, 0.25, 0.5, 0.75, 1.0]); ax1.set_xlabel("Fraction called R by PRGminer"); ax1.set_title("(A) Calls within each architecture", fontsize=8)
    v = [a["calls_by_arch"].get(c, 0) for c in cats]
    ax2.barh(range(len(cats)), v, color=[OI[0] if c != "none" else OI[7] for c in cats]); ax2.set_yticks(range(len(cats))); ax2.set_yticklabels([])
    ax2.set_xlabel("Number of R calls"); ax2.set_title(f"(B) Composition of {a['n_called']:,} R calls", fontsize=8); fig.tight_layout(); save(fig, "fig6_arabidopsis")
print(sorted(os.listdir("figures")))
