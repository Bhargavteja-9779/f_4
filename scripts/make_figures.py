#!/usr/bin/env python3
"""v2 manuscript figures from results/statistics_v2.json -> figures/ (TIFF 300 dpi RGB + PNG). Okabe-Ito palette."""
import sys, json, os; sys.path.insert(0, "src")
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image
from rprot import sets
os.makedirs("figures", exist_ok=True)
plt.rcParams.update({"font.size": 8, "font.family": "DejaVu Sans", "axes.spines.top": False, "axes.spines.right": False})
OI = ["#0072B2", "#E69F00", "#009E73", "#D55E00", "#CC79A7", "#56B4E9", "#F0E442", "#000000"]
S = json.load(open("results/statistics_v2.json"))
def save(fig, name):
    fig.savefig(f"figures/{name}.png", dpi=150, bbox_inches="tight")
    fig.savefig(f"figures/{name}.tiff", dpi=300, bbox_inches="tight", pil_kwargs={"compression": "tiff_lzw"}); plt.close(fig)
    im = Image.open(f"figures/{name}.tiff");
    if im.mode == "RGBA": im.convert("RGB").save(f"figures/{name}.tiff", compression="tiff_lzw")
# Fig 1 design
fig, ax = plt.subplots(figsize=(7.1, 2.4)); ax.axis("off")
for x, t in [(0.01, "Immune positives\nRefPlantNLR +\nSwiss-Prot receptors\nwith defence GO"),
             (0.21, "Negatives\nN_gen (generic)\nN_gen_len (length-matched)\nN_dev (developmental\nreceptors)"),
             (0.43, "Dual-function\nreceptors\n(immune + developmental;\nscored, not trained)"),
             (0.63, "Protocols\n30%-cluster-disjoint\n+ random CV, 10 seeds\nnested tuning"),
             (0.83, "Predictors\nPRGminer (released);\nCKSAAP-SVM; AAC/DPC-RF;\nESM2+LR; BLAST; Pfam;\nlength")]:
    ax.add_patch(plt.Rectangle((x, 0.08), 0.17, 0.84, fill=False, lw=1)); ax.text(x + 0.085, 0.5, t, ha="center", va="center", fontsize=6.3)
save(fig, "fig1_design")
# Fig 2 PRGminer calls
e1 = S["E1"]; keys = ["P", "N_dev", "D_dual", "N_gen", "N_gen_len"]; lab = {"P": "Immune\n(positives)", "N_dev": "Developmental\nreceptors", "D_dual": "Dual-function\nreceptors", "N_gen": "Generic", "N_gen_len": "Length-matched\ngeneric"}
r = [e1[k]["rate"] for k in keys]; lo = [max(0, e1[k]["rate"] - e1[k]["ci"][0]) for k in keys]; hi = [max(0, e1[k]["ci"][1] - e1[k]["rate"]) for k in keys]
fig, ax = plt.subplots(figsize=(3.6, 2.6)); ax.bar(range(len(keys)), r, yerr=[lo, hi], color=[OI[2], OI[3], OI[4], OI[0], OI[5]], capsize=3)
for i, k in enumerate(keys): ax.text(i, r[i] + 0.05, f"{e1[k]['called_R']}/{e1[k]['n']}", ha="center", fontsize=6)
ax.set_xticks(range(len(keys))); ax.set_xticklabels([lab[k] for k in keys], fontsize=6.5); ax.set_ylabel("Fraction called R by PRGminer"); ax.set_ylim(0, 1.18); save(fig, "fig2_prgminer")
# Fig 3 tiers
E2 = S["E2"]; methods = [m for m in ["length_lr", "pfam_rule", "rf_aacdpc", "svm_cksaap", "blast_nn", "esm8m_lr", "esm35m_lr"] if m in E2]
short = {"length_lr": "Length", "pfam_rule": "Pfam rule", "rf_aacdpc": "AAC/DPC-RF", "svm_cksaap": "CKSAAP-SVM", "blast_nn": "BLAST-NN", "esm8m_lr": "ESM2-8M", "esm35m_lr": "ESM2-35M"}
tiers = [("N_gen", "(A) vs generic"), ("N_gen_len", "(B) vs length-matched"), ("N_dev", "(C) vs developmental"), ("D_dual", "(D) vs dual-function")]
fig, axs = plt.subplots(1, 4, figsize=(7.1, 3.0), sharey=True)
for ax, (k, t) in zip(axs, tiers):
    for p, c, off in [("random", OI[0], -0.18), ("cluster30", OI[3], 0.18)]:
        y = [E2[m][p][k]["mean"] if p in E2[m] else np.nan for m in methods]; e = [E2[m][p][k]["sd"] if p in E2[m] and E2[m][p][k]["n_seeds"] > 1 else 0 for m in methods]
        ax.barh(np.arange(len(methods)) + off, y, height=0.34, xerr=e, color=c, label="random CV" if p == "random" else "cluster-disjoint CV")
    ax.axvline(0.5, ls=":", c="k", lw=0.8); ax.set_xlim(0, 1.02); ax.set_title(t, fontsize=7.5); ax.set_xlabel("AUROC")
axs[0].set_yticks(range(len(methods))); axs[0].set_yticklabels([short[m] for m in methods])
h, l = axs[0].get_legend_handles_labels(); fig.legend(h, l, loc="lower center", ncol=2, fontsize=7, frameon=False, bbox_to_anchor=(0.5, -0.04)); fig.tight_layout(); save(fig, "fig3_e2_auroc")
# Fig 4 lengths
b = sets.load_benchmark(); fig, ax = plt.subplots(figsize=(3.4, 2.4))
for g, c, l in [("P", OI[2], "Immune"), ("N_dev", OI[3], "Developmental"), ("N_gen", OI[0], "Generic")]:
    ax.hist(np.log10(b.length[b.grp == g]), bins=40, density=True, histtype="step", color=c, label=l, lw=1.2)
ax.set_xlabel("Protein length (log10 aa)"); ax.set_ylabel("Density"); ax.legend(fontsize=6, frameon=False); save(fig, "fig4_length")
# Fig 5 E3 with null band
if "E3" in S:
    E3 = S["E3"]["methods"]; ms = [m for m in ["length_lr", "rf_aacdpc", "svm_cksaap", "blast_nn", "esm8m_lr", "esm35m_lr"] if m in E3]
    fig, ax = plt.subplots(figsize=(3.8, 2.6))
    for i, m in enumerate(ms):
        c = E3[m]["cluster30"]; ax.plot([c["null_q05"], c["null_q95"]], [i, i], color="#999999", lw=5, alpha=0.5, solid_capstyle="butt")
        ax.plot(c["obs_seed0"], i, "o", color=OI[3], ms=6, label="observed" if i == 0 else None)
        if c.get("drop_dominant") is not None: ax.plot(c["drop_dominant"], i, "x", color=OI[0], ms=7, mew=2, label="drop dominant cluster" if i == 0 else None)
    ax.axvline(0.5, ls=":", c="k"); ax.set_yticks(range(len(ms))); ax.set_yticklabels([short.get(m, m) for m in ms]); ax.set_xlabel("AUROC (point = observed; band = permutation null 5-95%)"); ax.set_xlim(0, 1)
    ax.set_title(f"Immune ({S['E3']['subset']['n_pos']}) vs developmental ({S['E3']['subset']['n_neg']}) LRR receptors", fontsize=7); ax.legend(fontsize=6, frameon=False, loc="lower right"); save(fig, "fig5_e3")
# Fig 6 proteome
if "E4" in S:
    a = S["E4"]; cats = sorted(a["arch_counts"], key=lambda c: -a["arch_counts"][c]); lab6 = {"none": "No receptor/kinase", "cytoplasmic-kinase": "Cytoplasmic kinase"}
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.1, 2.8))
    fr = [a["called_frac_by_arch"].get(c, 0) for c in cats]
    col = [OI[7] if c == "none" else (OI[1] if c == "cytoplasmic-kinase" else OI[0]) for c in cats]
    ax1.barh(range(len(cats)), fr, color=col)
    for i_, c in enumerate(cats): ax1.text(1.02, i_, f"{a['calls_by_arch'].get(c, 0)}/{a['arch_counts'][c]}", va="center", fontsize=6)
    ax1.set_yticks(range(len(cats))); ax1.set_yticklabels([lab6.get(c, c) for c in cats], fontsize=6.5); ax1.set_xlim(0, 1.35); ax1.set_xticks([0, 0.5, 1.0]); ax1.set_xlabel("Fraction called R"); ax1.set_title("(A) Calls within architecture", fontsize=8)
    v = [a["calls_by_arch"].get(c, 0) for c in cats]; ax2.barh(range(len(cats)), v, color=col); ax2.set_yticks(range(len(cats))); ax2.set_yticklabels([])
    ax2.set_xlabel("Number of R calls"); ax2.set_title(f"(B) Composition of {a['n_called']:,} calls", fontsize=8); fig.tight_layout(); save(fig, "fig6_arabidopsis")
if os.path.exists("results/e5_ablation.json"):
    e5 = json.load(open("results/e5_ablation.json"))["groups"]
    fig, axes = plt.subplots(1, 2, figsize=(7.1, 2.9), sharey=True)
    panels = [("NLR", "NLR\n(defining domain: NB-ARC)"), ("RLK", "Receptor-like kinase\n(defining domain: kinase)")]
    labels = ["Delete\ndomain", "Shuffle\ndomain", "Delete random\n(length-matched)"]
    cols = [OI[3], OI[1], OI[7]]
    for ax, (g, title) in zip(axes, panels):
        v = e5[g]
        vals = [v["flip_delete_domain"], v["flip_shuffle_domain_mean"], v["flip_control_delete_random_mean"]]
        errs = [0, v["flip_shuffle_domain_sd"], v["flip_control_delete_random_sd"]]
        ax.bar(range(3), vals, yerr=errs, color=cols, capsize=3)
        for i_, val in enumerate(vals): ax.text(i_, val + 0.02, f"{val*100:.0f}%" if val >= 0.1 or val == 0 else f"{val*100:.1f}%", ha="center", fontsize=6.5)
        ax.set_xticks(range(3)); ax.set_xticklabels(labels, fontsize=6.5); ax.set_ylim(0, 0.42)
        ax.set_title(f"{title}  (n={v['n_eligible']})", fontsize=7.5)
    axes[0].set_ylabel("Fraction of R calls flipped to non-R"); fig.tight_layout(); save(fig, "fig7_ablation")
if os.path.exists("results/e5_ablation.json"):
    J = json.load(open("results/e5_ablation.json")); g = J["groups"]; lg = J.get("lrr_groups", {})
    if lg:
        bars = [("NLR: NB-ARC", g["NLR"]["flip_shuffle_domain_mean"], g["NLR"]["flip_shuffle_domain_sd"], OI[0]),
                ("NLR: Pfam LRR", lg["NLR_pfam_lrr"]["flip_shuffle_mean"], lg["NLR_pfam_lrr"].get("flip_shuffle_sd", 0), OI[0]),
                ("NLR: post-NB-ARC\n(C-term, incl. LRR)", lg["NLR_post_nbarc"]["flip_shuffle_mean"], lg["NLR_post_nbarc"]["flip_shuffle_sd"], OI[2]),
                ("NLR: NB-ARC +\npost-NB-ARC", lg["NLR_nbarc_plus_post"]["flip_shuffle_mean"], lg["NLR_nbarc_plus_post"]["flip_shuffle_sd"], OI[2]),
                ("RLK: kinase", g["RLK"]["flip_shuffle_domain_mean"], g["RLK"]["flip_shuffle_domain_sd"], OI[1]),
                ("RLK: LRR\nectodomain", lg["RLK_lrr_ecto"]["flip_shuffle_mean"], lg["RLK_lrr_ecto"].get("flip_shuffle_sd", 0), OI[1])]
        fig, ax = plt.subplots(figsize=(7.1, 3.0))
        labs = [b[0] for b in bars]; vals = [b[1] for b in bars]; errs = [b[2] for b in bars]; cols = [b[3] for b in bars]
        ax.bar(range(len(bars)), vals, yerr=errs, color=cols, capsize=3)
        for i_, v in enumerate(vals): ax.text(i_, v + 0.015, f"{v*100:.0f}%" if v >= 0.1 else f"{v*100:.1f}%", ha="center", fontsize=6.5)
        ax.set_xticks(range(len(bars))); ax.set_xticklabels(labs, fontsize=6.3); ax.set_ylim(0, 0.45)
        ax.set_ylabel("Fraction of R calls flipped\n(region shuffled in place)")
        ax.set_title("Region-resolved ablation: where the R call lives", fontsize=8)
        fig.tight_layout(); save(fig, "fig8_region_ablation")
print(sorted(os.listdir("figures")))
