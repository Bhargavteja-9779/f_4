"""v2 external evaluation (amendments A2, A4). One logged access."""
import os, json, numpy as np, pandas as pd
from rprot import sets, e2_cv, e2v2, models, prgminer_eval, stats
from rprot.access_log import log_access
OUT = os.path.join(sets.ROOT, "results", "release_v2")
METHODS = ["length_lr", "rf_aacdpc", "svm_cksaap", "esm8m_lr", "esm35m_lr", "blast_nn"]
def run(reason):
    os.makedirs(OUT, exist_ok=True); log_access("RELEASE v2: external PRGdb5 new reference proteins (<40% and <90% identity)", reason)
    d = sets.load_benchmark(); ext = sets.prgdb_external(d); ext = ext[ext.keep90].reset_index(drop=True)
    ext["y"] = 1; ext["length"] = ext.seq.str.len(); ext["arch"] = "unknown"; ext["grp"] = "EXT"
    p, c2, _ = prgminer_eval.score(ext.seq.tolist()); ext["prg_call_R"] = p >= 0.5
    res = {"n_keep40": int(ext.keep.sum()), "n_keep90": len(ext), "prgminer": {}}
    for k, m in [("keep40", ext.keep.values), ("keep90", np.ones(len(ext), bool))]:
        kk, n = int(ext.prg_call_R[m].sum()), int(m.sum()); res["prgminer"][k] = dict(called_R=kk, n=n, rate=kk / n, ci=list(stats.wilson(kk, n)))
    gen_cl = np.array(sorted(d.clu30[d.grp == "N_gen"].unique())); rng = np.random.default_rng(sets.SEED)
    calib_cl = set(rng.choice(gen_cl, size=int(0.2 * len(gen_cl)), replace=False))
    calib = d[(d.grp == "N_gen") & d.clu30.isin(calib_cl)].reset_index(drop=True)
    train = d[d.grp.isin(["P", "N_gen"]) & ~((d.grp == "N_gen") & d.clu30.isin(calib_cl))].reset_index(drop=True)
    for method in METHODS:
        if method == "blast_nn":
            from rprot.release import _blast_score
            sc_cal = _blast_score(train, calib, "v2cal"); sc_ext = _blast_score(train, ext, "v2ext")
        else:
            Xtr = e2_cv.feats(train, method); cfg = e2v2.inner_tune(method, train, Xtr, "cluster30", 0)
            mdl = models.make_sklearn(method, cfg, 0).fit(Xtr, train.y.values)
            sc_cal = models.sk_score(mdl, e2_cv.feats(calib, method)); sc_ext = models.sk_score(mdl, e2_cv.feats(ext, method))
        thr = np.quantile(sc_cal, 0.95); call = sc_ext > thr; r = {}
        for k, m in [("keep40", ext.keep.values), ("keep90", np.ones(len(ext), bool))]:
            kk, n = int(call[m].sum()), int(m.sum()); r[k] = dict(sens=kk / n, n=n, ci=list(stats.wilson(kk, n)))
        res[method] = r; print("ext", method, {k: round(v["sens"], 3) for k, v in r.items()}, flush=True)
    ext.drop(columns=["seq"]).to_csv(os.path.join(OUT, "external_prgminer.csv.gz"), index=False)
    json.dump(res, open(os.path.join(OUT, "external_metrics.json"), "w"), indent=1)
if __name__ == "__main__":
    import sys; run(" ".join(sys.argv[1:]))
