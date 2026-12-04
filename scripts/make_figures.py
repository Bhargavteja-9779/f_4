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
    im.convert("RGB").save(f"figures/{name}.tiff", compression="tiff_lzw", dpi=(300, 300))   # RGB, 300 dpi tag (Frontiers)
# Fig 1 design (counts read from statistics_v2.json)
from matplotlib.patches import FancyBboxPatch
E1 = S["E1"]; n = lambda k: f"{E1[k]['n']:,}"
fig, ax = plt.subplots(figsize=(7.1, 3.5)); ax.set_xlim(-0.005, 1.005); ax.set_ylim(-0.03, 1.0); ax.axis("off")
def box(x, y, w, h, title, body, col):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.006,rounding_size=0.012", fc=col, ec="#444444", lw=0.6, alpha=0.9))
    ax.text(x + 0.012, y + h - 0.03, title, ha="left", va="top", fontsize=6.6, fontweight="bold")
    ax.text(x + 0.012, y + h - 0.085, body, ha="left", va="top", fontsize=5.9, linespacing=1.35)
def arrow(x0, y0, x1, y1): ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", lw=0.8, color="#444444"))
ax.text(0.15, 0.985, "Labelled proteins", ha="center", va="top", fontsize=7.5, fontweight="bold")
ax.text(0.50, 0.985, "Evaluations", ha="center", va="top", fontsize=7.5, fontweight="bold")
ax.text(0.85, 0.985, "Questions", ha="center", va="top", fontsize=7.5, fontweight="bold")
box(0.00, 0.66, 0.30, 0.26, f"Immune positives (n = {n('P')})", "Validated NLRs (RefPlantNLR) and\nplant receptors with experimental\ndefence annotation (Swiss-Prot)", "#D9EAD3")
box(0.00, 0.20, 0.30, 0.42, "Negatives (three tiers)", f"Generic plant proteins (n = {n('N_gen')})\nLength-matched generic (n = {n('N_gen_len')})\nDevelopmental receptors with the\nsame architectures (n = {n('N_dev')})", "#FCE5CD")
box(0.00, -0.02, 0.30, 0.19, f"Dual-function (n = {n('D_dual')})", "Immune and developmental\nevidence; scored, never trained", "#EAD1DC")
box(0.37, 0.70, 0.27, 0.22, "Released PRGminer", "Run unchanged on every set,\nthe external set and six proteomes", "#DDEBF7")
box(0.37, 0.36, 0.27, 0.30, "Retrained predictors", "Composition RF and SVM, ESM2,\nBLAST, domain rule, length;\ncluster-disjoint and random CV,\nten seeds, nested tuning", "#DDEBF7")
box(0.37, -0.02, 0.27, 0.34, "Within one architecture", "Immune vs developmental LRR\nreceptors, trained on this\ncontrast; permutation null;\nrefit without largest cluster", "#DDEBF7")
box(0.71, 0.70, 0.29, 0.22, "Does it flag receptors?", "Call rates on developmental\nreceptors and on crop proteomes", "#F3F3F3")
box(0.71, 0.36, 0.29, 0.30, "Is accuracy architecture?", "AUROC by negative tier;\ndomain rule and length baselines;\nexternal distant R genes", "#F3F3F3")
box(0.71, -0.02, 0.29, 0.34, "Is immune function learned?", "AUROC against the null;\nminimum detectable effect", "#F3F3F3")
for y in (0.81, 0.51, 0.16): arrow(0.645, y, 0.705, y)
for y0, y1 in ((0.79, 0.81), (0.79, 0.56), (0.41, 0.48), (0.41, 0.16), (0.08, 0.42)): arrow(0.305, y0, 0.365, y1)
save(fig, "fig1_design")
# Fig 2 PRGminer calls
e1 = S["E1"]; keys = ["P", "N_dev", "D_dual", "N_gen", "N_gen_len"]; lab = {"P": "Immune\n(positives)", "N_dev": "Developmental\nreceptors", "D_dual": "Dual-\nfunction\nreceptors", "N_gen": "Generic", "N_gen_len": "Length-\nmatched\ngeneric"}
r = [e1[k]["rate"] for k in keys]; lo = [max(0, e1[k]["rate"] - e1[k]["ci"][0]) for k in keys]; hi = [max(0, e1[k]["ci"][1] - e1[k]["rate"]) for k in keys]
fig, ax = plt.subplots(figsize=(4.4, 2.8)); ax.bar(range(len(keys)), r, yerr=[lo, hi], color=[OI[2], OI[3], OI[4], OI[0], OI[5]], capsize=3)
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
        if c.get("drop_dominant") is not None: ax.plot(c["drop_dominant"], i, "x", color=OI[0], ms=7, mew=2, label="dominant cluster removed from evaluation" if i == 0 else None)
        dd = S.get("E3_dropdom", {}).get("methods", {}).get(m, {}).get("cluster30")
        if dd: ax.plot(dd["obs_seed0"], i, "^", mfc="white", mec=OI[5], mew=1.5, ms=6, label="refitted without dominant cluster" if i == 0 else None)
    ax.axvline(0.5, ls=":", c="k"); ax.set_yticks(range(len(ms))); ax.set_yticklabels([short.get(m, m) for m in ms]); ax.set_xlabel("AUROC (point = observed; band = permutation null 5-95%)"); ax.set_xlim(0, 1)
    ax.set_title(f"Immune ({S['E3']['subset']['n_pos']}) vs developmental ({S['E3']['subset']['n_neg']}) LRR receptors", fontsize=7); ax.legend(fontsize=5.5, frameon=False, loc="lower left"); save(fig, "fig5_e3")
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
# Fig 7 crop proteomes (E5)
if "E5" in S:
    E = S["E5"]["species"]; order = [k for k in ["arabidopsis", "rice", "maize", "tomato", "potato", "soybean"] if k in E]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.1, 2.8))
    cats = [("frac_calls_NLR", "NLR", OI[0]), ("frac_calls_nonNLR_receptor_or_kinase", "Other receptor / kinase", OI[1]), ("frac_calls_none", "No receptor or kinase", "#999999")]
    left = np.zeros(len(order))
    for key, lab, col in cats:
        v = np.array([E[k][key] for k in order]); ax1.barh(range(len(order)), v, left=left, color=col, label=lab); left += v
    other = 1 - left; ax1.barh(range(len(order)), other, left=left, color="#DDDDDD", label="TIR-only / other")
    ax1.set_yticks(range(len(order))); ax1.set_yticklabels([f"{k.capitalize()} ({E[k]['n_called']:,})" for k in order]); ax1.set_xlim(0, 1); ax1.set_xlabel("Fraction of PRGminer R calls")
    ax1.set_title("(A) Architecture of R calls", fontsize=8); ax1.legend(fontsize=6, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=2)
    for j, (T, mk) in enumerate([(30, "s"), (40, "o"), (60, "^")]):
        for i, k in enumerate(order):
            h = E[k][f"id{T}"]
            if h["frac_dev_among_homolog"] is None: continue
            lo, hi = h["frac_dev_ci"]; y = i + (j - 1) * 0.22
            ax2.plot([lo, hi], [y, y], c=OI[3] if T == 40 else "#888888", lw=1); ax2.plot(h["frac_dev_among_homolog"], y, mk, c=OI[3] if T == 40 else "#888888", ms=4, label=f"\u2265{T}% identity" if i == 0 else None)
    ax2.set_yticks(range(len(order))); ax2.set_yticklabels([]); ax2.set_xlim(0, 1); ax2.set_xlabel("Share of calls whose nearest characterised\nhomolog is a developmental receptor (95% CI)")
    ax2.set_title("(B) Nearest characterised homolog", fontsize=8); ax2.legend(fontsize=6, frameon=False, loc="lower right"); fig.tight_layout(); save(fig, "fig7_crops")
# Fig 8 perturbation attribution (E6, amendment A9)
if os.path.exists("results/runs_v2/E6/predictions.csv.gz"):
    P6 = pd.read_csv("results/runs_v2/E6/predictions.csv.gz")
    order = [("dpc", "Dipeptide-preserving\nshuffle"), ("deldom", "Delete architecture\ndomain"),
             ("delctrl", "Delete non-domain\ncontrol"), ("aa", "Single-residue\nshuffle")]
    data = [(P6["p_" + k] - P6["p_orig"]).values for k, _ in order]
    fig, ax = plt.subplots(figsize=(7.1, 3.0))
    bp = ax.boxplot(data, vert=True, showfliers=False, widths=0.6, patch_artist=True, medianprops=dict(color="black"))
    for patch, c in zip(bp["boxes"], [OI[2], OI[0], OI[5], OI[3]]): patch.set_facecolor(c); patch.set_alpha(0.8)
    ax.axhline(0, color="0.4", lw=0.8, ls=":")
    ax.set_xticks(range(1, len(order) + 1)); ax.set_xticklabels([x for _, x in order], fontsize=7)
    ax.set_ylabel("Change in released R-probability\n(perturbed \u2212 original)")
    ax.set_title("Released PRGminer call versus input perturbation", fontsize=8)
    fig.tight_layout(); save(fig, "fig8_perturbation")
# Fig 9 E7 function-transfer horizon
if "E7" in S:
    caps = [100, 90, 80, 70, 60, 50, 40, 35, 30, 25, 20]
    panels = [("cov50", "Identity defined by aligned region (>=50% coverage)"),
              ("anycov", "Identity defined by any homologous region (strict)")]
    methplot = [("blast_nn", "BLAST homology", OI[3], "-"),
                ("esm650m_knn", "ESM2-650M (kNN)", OI[0], "-"),
                ("esm35m_knn", "ESM2-35M (kNN)", OI[5], "--"),
                ("nonrd", "non-RD kinase motif", OI[2], ":")]
    fig, axes = plt.subplots(1, 2, figsize=(7.1, 3.2), sharey=True)
    for ax, (tag, sub) in zip(axes, panels):
        E = S["E7"].get(tag, {}).get("methods", {})
        for m, lab, col, ls in methplot:
            if m not in E: continue
            xs = [c for c in caps if str(c) in E[m]]
            ys = [E[m][str(c)]["strat_auc"] for c in xs]
            lo = [E[m][str(c)]["lo"] for c in xs]; hi = [E[m][str(c)]["hi"] for c in xs]
            ax.plot(xs, ys, ls, color=col, lw=1.3, label=lab, marker="o", ms=2.5)
            if m in ("blast_nn", "esm650m_knn"): ax.fill_between(xs, lo, hi, color=col, alpha=0.12, lw=0)
        ax.axhline(0.5, color="0.4", lw=0.8, ls=":")
        ax.set_xlim(102, 18); ax.invert_xaxis()
        ax.set_xlabel("Maximum reference identity allowed (%)"); ax.set_title(sub, fontsize=6.8)
    axes[0].set_ylabel("Architecture-stratified AUROC\n(immune vs developmental)")
    axes[0].legend(fontsize=5.8, frameon=False, loc="lower left")
    fig.suptitle("Function-transfer horizon: immune vs developmental receptors", fontsize=8.5)
    fig.tight_layout(); save(fig, "fig9_horizon")
# Fig 10 E8 representational geometry
if "E8" in S and os.path.exists("results/runs_v2/E8/projection.csv"):
    import pandas as _pd
    pr = _pd.read_csv("results/runs_v2/E8/projection.csv")
    fig, axes = plt.subplots(1, 3, figsize=(7.1, 2.6))
    archs = sorted(pr.arch.unique())
    cmap = {a: OI[i % len(OI)] for i, a in enumerate(archs)}
    for a in archs:
        q = pr[pr.arch == a]; axes[0].scatter(q.x, q.y, s=9, c=cmap[a], label=a, alpha=0.8, linewidths=0)
    axes[0].set_title("Coloured by architecture", fontsize=7); axes[0].legend(fontsize=4.6, frameon=False, markerscale=0.8, loc="best")
    for f, c in [("immune", OI[3]), ("developmental", OI[0])]:
        q = pr[pr.func == f]; axes[1].scatter(q.x, q.y, s=9, c=c, label=f, alpha=0.8, linewidths=0)
    axes[1].set_title("Coloured by function", fontsize=7); axes[1].legend(fontsize=5.5, frameon=False, loc="best")
    for ax in axes[:2]: ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("t-SNE 1", fontsize=6); ax.set_ylabel("t-SNE 2", fontsize=6)
    reps = [r for r in ["ESM2-8M", "ESM2-35M", "ESM2-150M", "ESM2-650M", "AAC+DPC", "CKSAAP"] if r in S["E8"]["reps"]]
    ra = [S["E8"]["reps"][r]["r2_arch"] for r in reps]; rf = [S["E8"]["reps"][r]["r2_func"] for r in reps]
    xp = np.arange(len(reps)); axes[2].bar(xp - 0.2, ra, 0.4, color=OI[1], label="architecture"); axes[2].bar(xp + 0.2, rf, 0.4, color=OI[4], label="function")
    axes[2].set_xticks(xp); axes[2].set_xticklabels(reps, rotation=40, ha="right", fontsize=5.2)
    axes[2].set_ylabel("Variance explained (R²)", fontsize=6.5); axes[2].set_title("Architecture vs function", fontsize=7); axes[2].legend(fontsize=5.5, frameon=False)
    fig.suptitle("Embeddings organise receptors by architecture, not immune function", fontsize=8.2)
    fig.tight_layout(); save(fig, "fig10_geometry")
# Fig 11 E10 calibration
if "E10" in S:
    M = S["E10"]["models"]; names = [n for n in ["PRGminer", "AAC/DPC-RF", "ESM2-8M", "ESM2-35M"] if n in M]
    fig, axes = plt.subplots(1, 2, figsize=(7.1, 3.0))
    for i, n in enumerate(names):
        rel = M[n]["reliability"]
        if rel: axes[0].plot([b["conf"] for b in rel], [b["acc"] for b in rel], "-o", ms=3, lw=1.1, color=OI[i], label=n)
    axes[0].plot([0, 1], [0, 1], ":", color="0.5", lw=0.8)
    axes[0].set_xlabel("Predicted R-probability"); axes[0].set_ylabel("Fraction truly immune (positives vs developmental)")
    axes[0].set_title("Reliability", fontsize=7.5); axes[0].legend(fontsize=5.8, frameon=False, loc="upper left")
    tiers = ["generic", "generic_len", "developmental"]; tlab = ["generic", "length-matched", "developmental"]
    xp = np.arange(len(tiers))
    for i, n in enumerate(names):
        mp = [M[n]["tiers"].get(t, {}).get("mean_p", np.nan) for t in tiers]
        axes[1].bar(xp + (i - 1.5) * 0.2, mp, 0.2, color=OI[i], label=n)
    axes[1].set_xticks(xp); axes[1].set_xticklabels(tlab, fontsize=6.5)
    axes[1].set_ylabel("Mean predicted R-probability"); axes[1].axhline(0.5, color="0.5", ls=":", lw=0.8)
    axes[1].set_title("Confidence on true negatives", fontsize=7.5); axes[1].legend(fontsize=5.8, frameon=False)
    fig.suptitle("Models are confidently wrong on developmental receptors", fontsize=8.2)
    fig.tight_layout(); save(fig, "fig11_calibration")
print(sorted(os.listdir("figures")))
