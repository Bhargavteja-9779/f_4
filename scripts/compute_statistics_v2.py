#!/usr/bin/env python3
"""v2 statistics (amendments A1-A3) -> results/statistics_v2.json; v1 history kept in results/statistics_v1.json."""
import sys, os, glob, json; sys.path.insert(0, "src")
import numpy as np, pandas as pd
from scipy.stats import fisher_exact, rankdata
from sklearn.metrics import roc_auc_score
from rprot import sets, stats
B = 2000; R = {"version": "v2"}   # pre-registered 2,000 cluster-bootstrap resamples (A1 item 3)
d = sets.load_benchmark(); d = d.set_index("id")
grp = d.grp; arch = d.arch; clu = d.clu30
# ---------------- E1 v2
e1 = pd.read_csv("results/runs_v2/E1/predictions_benchmark_v2.csv.gz").set_index("id")
R["E1"] = {}
for g in ["P", "N_dev", "D_dual", "N_gen"]:
    m = e1.grp == g; k, n = int(e1.prg_call_R[m].sum()), int(m.sum()); lo, hi = stats.wilson(k, n)
    cl = e1[m].groupby("clu30").prg_call_R.mean()
    R["E1"][g] = dict(called_R=k, n=n, rate=k / n, ci=[lo, hi], n_clusters=int(cl.size), clusters_all_called=int((cl == 1).sum()))
m = e1.N_gen_len; k, n = int(e1.prg_call_R[m].sum()), int(m.sum()); R["E1"]["N_gen_len"] = dict(called_R=k, n=n, rate=k / n, ci=list(stats.wilson(k, n)))
a = R["E1"]; R["E1"]["fisher_Ndev_vs_Ngen_p"] = float(fisher_exact([[a["N_dev"]["called_R"], a["N_dev"]["n"] - a["N_dev"]["called_R"]], [a["N_gen"]["called_R"], a["N_gen"]["n"] - a["N_gen"]["called_R"]]])[1])
R["E1"]["P_by_arch"] = e1[e1.grp == "P"].groupby("arch").prg_call_R.agg(["sum", "count"]).to_dict(orient="index")
R["E1"]["Ndev_named"] = {k: bool(e1.prg_call_R.get(v, np.nan)) for k, v in {"BRI1": "O22476", "CLV1": "Q9SYQ8"}.items() if v in e1.index}
u = pd.read_csv("results/runs_v2/E1/predictions_unlabelled_receptors_v2.csv.gz"); R["E1"]["unlabelled_receptors"] = dict(called_R=int(u.prg_call_R.sum()), n=len(u))
# ---------------- E2 v2
def tier_masks():
    P = (grp == "P")
    T = {"N_gen": (P, grp == "N_gen"), "N_gen_len": (P, d.N_gen_len), "N_dev": (P, grp == "N_dev"), "D_dual": (P, grp == "D_dual"),
         "matched": (d.matched_sub & P, d.matched_sub & (grp == "N_dev"))}
    return {t: (p.values, n.values) for t, (p, n) in T.items()}
TM = tier_masks()
def _auc(sp, sn):
    np_, nn = len(sp), len(sn)
    if np_ == 0 or nn == 0: return np.nan, 0
    rr = rankdata(np.concatenate([sp, sn]))
    return (rr[:np_].sum() - np_ * (np_ + 1) / 2) / (np_ * nn), nn
def fw_auc_pre(scores_by_fold):
    num = den = 0.0
    for sp, sn in scores_by_fold:
        a, w = _auc(sp, sn)
        if not np.isnan(a): num += a * w; den += w
    return num / den if den else np.nan
rows = []; preds = {}
for fjs in glob.glob("results/runs_v2/E2/*/*/seed_*/metrics.json"):
    if fjs.split("/")[-3] not in ("cluster30", "random"): continue   # 40/60/90% identity sensitivity: scripts/secondary_v2.py
    m = json.load(open(fjs)); rows.append({k: v for k, v in m.items() if k != "configs"})
    if m["seed"] == 0:
        p = pd.read_csv(fjs.replace("metrics.json", "predictions.csv.gz")).set_index("id").reindex(d.index)
        preds[(m["method"], m["protocol"])] = (p.score.values, p.fold.values)
raw = pd.DataFrame(rows); raw.to_csv("results/raw_results_v2.csv", index=False)
R["E2"] = {}; T = ["N_gen", "N_gen_len", "N_dev", "D_dual", "matched"]
for (meth, prot), g in raw.groupby(["method", "protocol"]):
    R["E2"].setdefault(meth, {})[prot] = {t: dict(mean=float(g[f"auroc_{t}"].mean()), sd=float(g[f"auroc_{t}"].std(ddof=1)) if len(g) > 1 else 0.0, n_seeds=int(len(g))) for t in T}
R["E2_tier_sizes"] = {t: dict(n_pos=int(TM[t][0].sum()), n_neg=int(TM[t][1].sum()), n_neg_clusters=int(clu[TM[t][1]].nunique()), n_pos_clusters=int(clu[TM[t][0]].nunique())) for t in T}
# cluster bootstrap (seed-0 predictions, folds fixed), paired: protocol deltas per method; method deltas vs svm_cksaap under cluster30
cl_codes, cl_inv = np.unique(clu.values, return_inverse=True); members = [np.where(cl_inv == i)[0] for i in range(len(cl_codes))]
rng = np.random.default_rng(7); BOOT = [np.concatenate([members[i] for i in rng.integers(0, len(members), len(members))]) for _ in range(B)]
R["E2_boot"] = {}
clu_arr = clu.values
for t in T:
    pos, neg = TM[t]; res = {}; vals = {}
    for key, (s, f) in preds.items():
        # point estimate: fold-weighted
        sbf = [(s[pos & (f == k)], s[neg & (f == k)]) for k in np.unique(f)]
        pt = fw_auc_pre([(sp, sn) for sp, sn in sbf if len(sp) and len(sn)])
        # bootstrap: resample clusters; within each resample recompute fold-weighted using member scores
        bs = np.empty(B)
        for bi, ix in enumerate(BOOT):
            fi = f[ix]; pi = pos[ix]; ni = neg[ix]; si = s[ix]
            sbf2 = []
            for k in np.unique(fi):
                mk = fi == k; sp = si[mk & pi]; sn = si[mk & ni]
                if len(sp) and len(sn): sbf2.append((sp, sn))
            bs[bi] = fw_auc_pre(sbf2)
        vals[key] = bs
        res[f"{key[0]}__{key[1]}"] = dict(auroc=float(pt), ci=[float(np.nanpercentile(bs, 2.5)), float(np.nanpercentile(bs, 97.5))], n_dropped=int(np.isnan(bs).sum()))
    prot_d = {}
    for meth in {k[0] for k in preds}:
        if (meth, "cluster30") in vals and (meth, "random") in vals:
            dd = vals[(meth, "cluster30")] - vals[(meth, "random")]; dd = dd[~np.isnan(dd)]
            prot_d[meth] = dict(delta=float(res[f"{meth}__cluster30"]["auroc"] - res[f"{meth}__random"]["auroc"]), ci=[float(np.percentile(dd, 2.5)), float(np.percentile(dd, 97.5))], p=float(min(1.0, 2 * (1 + min(int((dd <= 0).sum()), int((dd >= 0).sum()))) / (len(dd) + 1))))
    adj = stats.holm({k: v["p"] for k, v in prot_d.items()}) if prot_d else {}
    for k in prot_d: prot_d[k]["p_holm"] = adj[k]
    meth_d = {}
    if ("svm_cksaap", "cluster30") in vals:
        for meth in {k[0] for k in preds}:
            if meth != "svm_cksaap" and (meth, "cluster30") in vals:
                dd = vals[(meth, "cluster30")] - vals[("svm_cksaap", "cluster30")]; dd = dd[~np.isnan(dd)]
                meth_d[meth] = dict(delta=float(res[f"{meth}__cluster30"]["auroc"] - res["svm_cksaap__cluster30"]["auroc"]), ci=[float(np.percentile(dd, 2.5)), float(np.percentile(dd, 97.5))], p=float(min(1.0, 2 * (1 + min(int((dd <= 0).sum()), int((dd >= 0).sum()))) / (len(dd) + 1))))
        adj = stats.holm({k: v["p"] for k, v in meth_d.items()}) if meth_d else {}
        for k in meth_d: meth_d[k]["p_holm"] = adj[k]
    R["E2_boot"][t] = dict(auroc=res, protocol_delta=prot_d, delta_vs_svm=meth_d)
# ---------------- E3 v2
A10_METHODS = ("esm150m_lr", "esm650m_lr")   # amendment A10: separate family of 4 tests
if os.path.exists("results/runs_v2/E3/subset.json"):
    R["E3"] = dict(subset=json.load(open("results/runs_v2/E3/subset.json")), methods={})
    for f in glob.glob("results/runs_v2/E3/*/results.json"):
        if f.split("/")[-2] not in A10_METHODS: R["E3"]["methods"][f.split("/")[-2]] = json.load(open(f))   # A10 models: own Holm family (E3_big), never in the A7 family (R10-4)
    # amendment A7: one Holm family over every E3 test run (methods x protocols)
    pv = {(m, pr): v[pr]["p_perm_seed0"] for m, v in R["E3"]["methods"].items() for pr in ("cluster30", "random") if pr in v}
    adj = stats.holm(pv) if pv else {}
    for (m, pr), a in adj.items():
        v = R["E3"]["methods"][m][pr]; v["p_perm_holm"] = a
        dd = v.get("drop_dominant")
        v["a7_robust"] = bool(a < 0.05 and dd is not None and dd > v["null_q95"])   # A7 criterion
    R["E3"]["holm_family_size"] = len(pv)
    R["E3"]["n_robust"] = int(sum(R["E3"]["methods"][m][pr].get("a7_robust", False) for (m, pr) in pv))
    _b = sets.load_benchmark(); _s = _b[_b.matched_sub]; _ath = _s.taxon_id == 3702   # species composition of the E3 subset (R05-2, V2-9)
    R["E3"]["arabidopsis_frac"] = dict(dev=float(_ath[_s.grp != "P"].mean()), imm=float(_ath[_s.grp == "P"].mean()), all=float(_ath.mean()))
    R["E3"]["min_detectable_range"] = [min(v["cluster30"]["null_q95"] for v in R["E3"]["methods"].values()),
                                       max(v["cluster30"]["null_q95"] for v in R["E3"]["methods"].values())]
# ---------------- S-A8: refit without the dominant cluster (sensitivity)
if os.path.exists("results/runs_v2/E3/subset_dropdom.json"):
    D = dict(subset=json.load(open("results/runs_v2/E3/subset_dropdom.json")), methods={})
    for f in glob.glob("results/runs_v2/E3/*/results_dropdom.json"):
        if f.split("/")[-2] not in A10_METHODS: D["methods"][f.split("/")[-2]] = json.load(open(f))
    pv = {(m, pr): v[pr]["p_perm_seed0"] for m, v in D["methods"].items() for pr in ("cluster30", "random") if pr in v}
    for (m, pr), a in (stats.holm(pv) if pv else {}).items(): D["methods"][m][pr]["p_perm_holm"] = a
    D["holm_family_size"] = len(pv); R["E3_dropdom"] = D
# ---------------- E4 v2
a4 = pd.read_csv("results/runs_v2/E4/arabidopsis_v2.csv.gz"); rec = a4.arch.isin(["NLR", "LRR-RLK", "LysM-RLK", "Lectin-RLK", "other-ectodomain-RLK", "LRR-RLP", "LysM-RLP", "TIR-only"])
R["E4"] = dict(n_genes=len(a4), n_called=int(a4.prg_call_R.sum()), n_receptor=int(rec.sum()), n_receptor_called=int((rec & a4.prg_call_R).sum()),
               n_cytokinase=int((a4.arch == "cytoplasmic-kinase").sum()), n_cytokinase_called=int(((a4.arch == "cytoplasmic-kinase") & a4.prg_call_R).sum()),
               n_other=int((a4.arch == "none").sum()), n_other_called=int(((a4.arch == "none") & a4.prg_call_R).sum()),
               called_frac_by_arch=a4.groupby("arch").prg_call_R.mean().round(4).to_dict(), calls_by_arch=a4[a4.prg_call_R].arch.value_counts().to_dict(), arch_counts=a4.arch.value_counts().to_dict())
R["E4"]["frac_calls_other"] = R["E4"]["n_other_called"] / R["E4"]["n_called"]; R["E4"]["frac_other_called"] = R["E4"]["n_other_called"] / R["E4"]["n_other"]
# ---------------- E5 (amendment A7): crop proteomes
E5 = {}
for f in sorted(glob.glob("results/runs_v2/E5/*/summary.json")):
    if os.path.exists(os.path.join(os.path.dirname(f), "DONE")): E5[f.split("/")[-2]] = json.load(open(f))
if E5:
    from statsmodels.stats.proportion import proportion_confint
    RLK = ["LRR-RLK", "LRR-RLP", "LysM-RLK", "LysM-RLP", "Lectin-RLK", "other-ectodomain-RLK"]
    for k in E5:   # among PRGminer calls with a cell-surface receptor architecture (not NLR): nearest characterised homolog at >=40%
        c = pd.read_csv(f"results/runs_v2/E5/{k}/calls_and_receptors.csv.gz"); c = c[c.prg_call_R & c.arch.isin(RLK)]
        h = c[c.nn40_label != "none"]; dev = int((h.nn40_label == "N_dev").sum()); imm = int(h.nn40_label.isin(["P_imm_exp", "P_refplantnlr"]).sum())
        lo, hi = proportion_confint(dev, len(h), method="wilson") if len(h) else (float("nan"), float("nan"))
        from sklearn.metrics import roc_auc_score
        hh = h[h.nn40_label.isin(["N_dev", "P_imm_exp", "P_refplantnlr"])]
        E5[k]["surface_score_auroc_imm_vs_dev"] = float(roc_auc_score(hh.nn40_label != "N_dev", hh.prg_p_R)) if hh.nn40_label.nunique() > 1 and (hh.nn40_label == "N_dev").any() else None
        E5[k]["surface"] = dict(n_called=int(len(c)), n_with_homolog=int(len(h)), n_dev=dev, n_imm=imm, n_dual=int((h.nn40_label == "D_dual").sum()),
                                frac_dev=dev / len(h) if len(h) else None, frac_dev_ci=[lo, hi])
    R["E5"] = dict(species=E5)
    crops = [k for k in E5 if k != "arabidopsis"]
    R["E5"]["n_species"] = len(E5); R["E5"]["n_crops"] = len(crops)
    for key in ("frac_calls_nonNLR_receptor_or_kinase", "frac_calls_NLR", "frac_calls_none"):
        vals = [E5[k][key] for k in crops] or [0.0]; R["E5"][key + "_crop_range"] = [min(vals), max(vals)]
    for T in (30, 40, 60):
        vals = [E5[k][f"id{T}"]["frac_dev_among_homolog"] for k in crops if E5[k][f"id{T}"]["frac_dev_among_homolog"] is not None] or [0.0]
        R["E5"][f"frac_dev_id{T}_crop_range"] = [min(vals), max(vals)]
    vals = [E5[k]["surface"]["frac_dev"] for k in crops if E5[k]["surface"]["frac_dev"] is not None] or [0.0]
    R["E5"]["surface_frac_dev_crop_range"] = [min(vals), max(vals)]
    vals = [E5[k]["id40"]["frac_with_homolog"] for k in crops]   # R10-10: share of calls that have any >=40% characterised homolog
    R["E5"]["frac_with_homolog_id40_crop_range"] = [min(vals), max(vals)]
    vals = [E5[k]["surface_score_auroc_imm_vs_dev"] for k in E5 if E5[k]["surface_score_auroc_imm_vs_dev"] is not None] or [0.0]
    R["E5"]["score_auroc_range"] = [min(vals), max(vals)]
    R["E5"]["n_called_total_crops"] = int(sum(E5[k]["n_called"] for k in crops))
    lab = pd.read_csv("data/processed/rprot_proteins.tsv", sep="\t").label
    _p = pd.read_csv("data/processed/rprot_proteins.tsv", sep="\t"); _p = _p[_p.label.isin(["P_imm_exp", "P_refplantnlr", "N_dev", "D_dual"])]
    _cls = _p.groupby("seq_sha1").label.agg(lambda x: {("P_imm_exp" if l == "P_refplantnlr" else l) for l in x})
    # unique sequences per class; identical sequences occur only within the immune class (RefPlantNLR and Swiss-Prot entries)
    R["E5"]["n_ref_imm"] = int(_cls.map(lambda c: c == {"P_imm_exp"}).sum()); R["E5"]["n_ref_dev"] = int(_cls.map(lambda c: c == {"N_dev"}).sum())
    R["E5"]["n_ref_dual"] = int(_cls.map(lambda c: c == {"D_dual"}).sum()); R["E5"]["n_ref_entries"] = int(len(_p)); R["E5"]["n_ref_crossclass_dups"] = int((_cls.map(len) > 1).sum())
    R["E5"]["nlr_rule_dev_total"] = int(sum(E5[k]["id40"]["nlr_rule_dev"] for k in E5))
# ---------------- R11-9 audit: labelled receptors in PRGdb reference sets
if os.path.exists("results/audit/ndev_in_prgdb.json"):
    a = json.load(open("results/audit/ndev_in_prgdb.json"))
    R["audit_prgdb"] = dict(ndev_in_prgdb4_id90=a["PRGdb4_reference"]["id90_cov80"].get("N_dev", 0), ndev_in_prgdb5_id90=a["PRGdb5_reference"]["id90_cov80"].get("N_dev", 0),
                            ndev_in_prgdb5_id70=a["PRGdb5_reference"]["id70_cov80"].get("N_dev", 0), n_dev=a["n"]["N_dev"])
# ---------------- E6 (perturbation attribution of the released model; amendment A9)
if os.path.exists("results/runs_v2/E6/predictions.csv.gz"):
    from scipy.stats import wilcoxon
    P6 = pd.read_csv("results/runs_v2/E6/predictions.csv.gz")
    P6["delfrac"] = P6.del_len / P6.length
    def _d(a, b): return (P6["p_" + a] - P6["p_" + b])
    dpc = _d("dpc", "orig"); aa = _d("aa", "orig")
    mdel = P6.del_len > 0; mctl = mdel & P6.ctrl_ok
    dd = _d("deldom", "orig")[mdel]; dc = _d("delctrl", "orig")[mctl]
    pos = P6.label.isin(["P_refplantnlr", "P_imm_exp"]); nlr = P6.label == "P_refplantnlr"
    wa = wilcoxon(aa[aa != 0], alternative="two-sided") if (aa != 0).any() else None
    pair = P6[mctl]
    wdel = wilcoxon((pair.p_deldom - pair.p_orig) - (pair.p_delctrl - pair.p_orig), alternative="two-sided")
    E6 = dict(
        n=int(len(P6)), euler_fail=int((~P6.euler_ok).sum()),
        call_R_frac={k: float((P6["p_" + k] >= 0.5).mean()) for k in ["orig", "dpc", "aa", "deldom", "delctrl"]},
        call_R_frac_nlr={k: float((P6.loc[nlr, "p_" + k] >= 0.5).mean()) for k in ["orig", "dpc", "aa", "deldom", "delctrl"]},
        mean_p={k: float(P6["p_" + k].mean()) for k in ["orig", "dpc", "aa", "deldom", "delctrl"]},
        dpc_dP_median=float(dpc.median()), dpc_dP_absmax=float(dpc.abs().max()),
        dpc_frac_within_0p01=float((dpc.abs() < 0.01).mean()), dpc_exact0=int((dpc == 0).sum()),
        aa_dP_median=float(aa.median()), aa_wilcoxon_p=(float(wa.pvalue) if wa else None),
        del_median_frac=float(P6.delfrac[mdel].median()),
        del_domain_dP_median=float(dd.median()), del_control_dP_median=float(dc.median()),
        del_domain_still_R_frac=float((P6.loc[mdel, "p_deldom"] >= 0.5).mean()),
        nlr_del_domain_still_R_frac=float((P6.loc[nlr & mdel, "p_deldom"] >= 0.5).mean()),
        del_domain_vs_control_wilcoxon_p=float(wdel.pvalue), n_del=int(mdel.sum()), n_ctl=int(mctl.sum()))
    E6["holm"] = {k: float(v) for k, v in stats.holm({k: E6[k] for k in ["aa_wilcoxon_p", "del_domain_vs_control_wilcoxon_p"] if E6[k] is not None}).items()}  # A9: Holm over the 2 defined tests
    R["E6"] = E6
# ---------------- external (release only)
if os.path.exists("results/release_v2/external_metrics.json"): R["external"] = json.load(open("results/release_v2/external_metrics.json"))
R["n_test_access"] = int(len(pd.read_csv("results/test_access_log.csv"))) if os.path.exists("results/test_access_log.csv") else 0
if os.path.exists("results/audit/fps_audit.json"): R["fps_audit"] = json.load(open("results/audit/fps_audit.json"))
if os.path.exists("results/secondary_v2.json"):   # A1 item 8 secondary analyses (scripts/secondary_v2.py)
    _s = json.load(open("results/secondary_v2.json")); _t = pd.DataFrame(_s["threshold_metrics"]); _c = _t[(_t.protocol == "cluster30") & (_t.tier == "N_dev")]
    _learned = _c[_c.method.isin(["blast_nn", "esm8m_lr", "esm35m_lr", "svm_cksaap", "length_lr"])]
    _id = _s["identity_sensitivity"]; ALT_ID = ("cluster40", "cluster60", "cluster90")   # alternatives to the primary 30% only (V3-8)
    R["secondary"] = dict(spec_Ndev_range_excl_rf=[float(_learned.spec.min()), float(_learned.spec.max())],
                          spec_Ndev_rf=float(_c[_c.method == "rf_aacdpc"].spec.iloc[0]), sens_P_range=[float(_c.sens.min()), float(_c.sens.max())],
                          blast_Ndev_id_range=[min(v["N_dev"] for k, v in _id["blast_nn"].items() if k in ALT_ID), max(v["N_dev"] for k, v in _id["blast_nn"].items() if k in ALT_ID)],
                          length_Ngen_id_range=[min(v["N_gen"] for k, v in _id["length_lr"].items() if k in ALT_ID), max(v["N_gen"] for k, v in _id["length_lr"].items() if k in ALT_ID)],
                          newcombe=_s["newcombe"], implied_precision_upper=_s["implied_precision_upper"])
if os.path.exists("results/audit/e3_strata.json"):   # R04-3 post-hoc descriptive strata
    _st = json.load(open("results/audit/e3_strata.json")); _lm = {m: v["cluster30"] for m, v in _st["methods"].items() if "cluster30" in v}
    _learn = [m for m in _lm if m not in ("blast_nn", "length_lr")]
    R["E3_strata"] = dict(_st, learned_rlk_range=[min(_lm[m]["rlk_only_auroc"] for m in _learn), max(_lm[m]["rlk_only_auroc"] for m in _learn)],
                          learned_lenmatch_range=[min(_lm[m]["length_matched_auroc"] for m in _learn), max(_lm[m]["length_matched_auroc"] for m in _learn)])
if os.path.exists("results/audit/phase2_kinases.json"): R["phase2"] = json.load(open("results/audit/phase2_kinases.json"))   # R01-6
if os.path.exists("results/audit/e3_dominant_cluster.json"): R["E3_dom"] = json.load(open("results/audit/e3_dominant_cluster.json"))   # V3-5
if os.path.exists("results/audit/error_analysis.json"):   # R00-13, R00-4 (scripts/error_analysis.py)
    _e = json.load(open("results/audit/error_analysis.json")); _k = _e["keep40"]["by_arch"]
    _rec = [a for a in _k if a not in ("none", "LysM-RLP")]
    R["errors"] = dict(ext40_n_nlr_kinase_rlk=int(sum(_k[a]["n"] for a in _rec)), ext40_called_nlr_kinase_rlk=int(sum(_k[a]["called"] for a in _rec)),
                       ext40_lysm_rlp=_k.get("LysM-RLP", {"n": 0, "called": 0}), ext40_none=_k.get("none", {"n": 0, "called": 0}),
                       ext40_n_missed=len(_e["keep40"]["missed"]), ara_none=_e["arabidopsis_none_calls"])
R["sets"] = {k: int(v) for k, v in sets.load_benchmark().label.value_counts().items()}   # benchmark label counts after de-duplication (R02-11)
if os.path.exists("results/audit/e3_extra.json"):   # R04-3, R11-6, R11-7 (scripts/e3_extra.py)
    R["E3_extra"] = json.load(open("results/audit/e3_extra.json")); _f = R["E3_extra"]["folds_seed0"]
    R["E3_extra"]["largest_fold"] = max(_f, key=lambda r: r["n"]); _o = [r for r in _f if r is not R["E3_extra"]["largest_fold"]]; R["E3_extra"]["clusters_per_fold_range"] = [min(r["clusters"] for r in _o), max(r["clusters"] for r in _o)]
for _k, _f in (("E6_encoding", "results/audit/e6_encoding.json"), ("ndev_near", "results/audit/ndev_near.json"), ("timing", "results/audit/timing.json")):   # amendment A10 / R06-1
    if os.path.exists(_f): R[_k] = {k: v for k, v in json.load(open(_f)).items() if k != "pairs"}
if "timing" in R:   # R06-1: pre-registered secondary outcomes (inference time, parameters); derived summaries
    _t = R["timing"]; _rng = _t.get("prgminer_ms_per_1000_range")
    if _rng: _t["prgminer_s_per_1000_range"] = [_rng[0] / 1000, _rng[1] / 1000]
    _et = _t.get("esm_throughput_cpu", {})
    if _et.get("esm35m"):   # hours to embed the largest proteome (soybean, 55,836 proteins) with ESM2-35M on CPU
        _np_max = max(v["n_proteins"] for v in _t.get("prgminer_per_proteome", {}).values()) if _t.get("prgminer_per_proteome") else 55836
        _t["esm35m_hours_largest_proteome"] = _np_max / _et["esm35m"]["seq_per_sec"] / 3600
    if _et and _t.get("prgminer_per_proteome"):   # R06-2: per-model embedding hours vs PRGminer minutes for the largest proteome
        _big_sp = max(_t["prgminer_per_proteome"].values(), key=lambda v: v["n_proteins"])
        _t["largest_proteome_n"] = _big_sp["n_proteins"]; _t["prgminer_minutes_largest_proteome"] = _big_sp["seconds"] / 60
        _t["esm_hours_largest_proteome"] = {k: _big_sp["n_proteins"] / v["seq_per_sec"] / 3600 for k, v in _et.items()}
# A10 item 1: larger ESM2 models in E3 (separate Holm family of their own)
_big = {}
for _m in ("esm150m_lr", "esm650m_lr"):
    _p = f"results/runs_v2/E3/{_m}/results.json"
    if os.path.exists(_p): _big[_m] = json.load(open(_p))
if _big:
    import numpy as _np
    _pv = {(m, pr): v[pr]["p_perm_seed0"] for m, v in _big.items() for pr in ("cluster30", "random") if pr in v}
    _adj = stats.holm(_pv)
    for (m, pr), a in _adj.items(): _big[m][pr]["p_perm_holm_a10"] = a
    _dd = {}
    for _m in _big:
        _p = f"results/runs_v2/E3/{_m}/results_dropdom.json"
        if os.path.exists(_p): _dd[_m] = json.load(open(_p))
    R["E3_big"] = dict(methods=_big, methods_dropdom=_dd, holm_family_size=len(_pv),
                       obs_range=[min(v["cluster30"]["obs_seed0"] for v in _big.values()), max(v["cluster30"]["obs_seed0"] for v in _big.values())],
                       n_pass=int(sum(1 for (m, pr) in _pv if pr == "cluster30" and _big[m][pr]["obs_seed0"] > _big[m][pr]["null_q95"] and _adj[(m, pr)] < 0.05)))
# A10 item 2: E3 with N_dev_near removed
_nf = {}
for _m in ("length_lr", "blast_nn", "esm8m_lr", "esm35m_lr"):
    _p = f"results/runs_v2/E3/{_m}/results_ndevfar.json"
    if os.path.exists(_p): _nf[_m] = json.load(open(_p))
if _nf: R["E3_ndevfar"] = dict(methods=_nf, subset=json.load(open("results/runs_v2/E3/subset_ndevfar.json")) if os.path.exists("results/runs_v2/E3/subset_ndevfar.json") else {})
if os.path.exists("results/runs_v2/E6/predictions.csv.gz"):   # R06-5/R07-6: controlled-subset effect sizes and composition
    _e6 = pd.read_csv("results/runs_v2/E6/predictions.csv.gz"); _c = _e6[_e6.ctrl_ok == True]
    if len(_c):
        R["E6_ctl"] = dict(n=int(len(_c)), mean_orig=float(_c.p_orig.mean()), mean_deldom=float(_c.p_deldom.mean()), mean_delctrl=float(_c.p_delctrl.mean()),
                           n_nlr=int(_c.arch.astype(str).str.contains("NLR").sum()), n_ndev=int((_c.label == "N_dev").sum()))
if os.path.exists("results/audit/a11_inner_cluster.json"):   # amendment A11 (R08-7): cluster-disjoint inner tuning folds in E3
    _a = json.load(open("results/audit/a11_inner_cluster.json"))
    R["A11"] = dict(methods=_a, n_methods=len(_a), n_exceed=int(sum(v["exceeds_q95"] for v in _a.values())),
                    obs_range=[min(v["obs_seed0"] for v in _a.values()), max(v["obs_seed0"] for v in _a.values())])
# E7 (amendment A12): function-transfer horizon
import glob as _glob
_e7 = {}
for _f in sorted(_glob.glob("results/runs_v2/E7/results_*.json")):
    _tag = os.path.basename(_f)[len("results_"):-len(".json")]
    _e7[_tag] = json.load(open(_f))
if _e7:
    R["E7"] = _e7
    # headline from the primary (cov50) whole-sequence run and the strict (anycov) run
    def _hz(tag, m): return _e7.get(tag, {}).get("horizon", {}).get(m)
    R["E7_summary"] = dict(
        n=_e7[list(_e7)[0]]["n"], n_immune=_e7[list(_e7)[0]]["n_immune"], n_clusters=_e7[list(_e7)[0]]["n_clusters30"],
        blast_horizon_cov50=_hz("cov50", "blast_nn"), blast_horizon_anycov=_hz("anycov", "blast_nn"),
        esm650_knn_horizon_cov50=_hz("cov50", "esm650m_knn"), esm650_knn_horizon_anycov=_hz("anycov", "esm650m_knn"))

# E8/E9/E10 (amendments A13/A14/A15)
if os.path.exists("results/runs_v2/E8/results.json"):
    R["E8"] = json.load(open("results/runs_v2/E8/results.json"))
    _e = R["E8"]["reps"].get("ESM2-650M", {})
    if _e: R["E8"]["headline"] = dict(model="ESM2-650M", r2_arch=_e["r2_arch"], r2_func=_e["r2_func"],
                                      ratio=_e["r2_arch"] / max(_e["r2_func"], 1e-9), knn_arch=_e["knn_arch"], knn_func=_e["knn_func"])
for _m in ("cov50", "anycov"):
    _p = f"results/runs_v2/E7/e9_{_m}.json"
    if os.path.exists(_p): R.setdefault("E9", {})[_m] = json.load(open(_p))
    for _l in R.get("E9", {}).get(_m, {}).get("labels", {}).values():
        if "n" in _l: _l["n_neg"] = _l["n"] - _l["n_pos"]
if os.path.exists("results/runs_v2/E10/results.json"):
    R["E10"] = json.load(open("results/runs_v2/E10/results.json"))

json.dump(R, open("results/statistics_v2.json", "w"), indent=1, default=float); print("written statistics_v2.json; keys:", list(R))
