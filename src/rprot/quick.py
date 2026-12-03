"""Quick mode (v2): every code path on a small subsample (<10 min on 4 CPU). results/quick/ only."""
import os, json, time, numpy as np, pandas as pd
from rprot import sets, e2v2, e3v2, features, models, stats, prgminer_eval
def run(seed=0):
    t0 = time.time(); out = os.path.join(sets.ROOT, "results", "quick"); os.makedirs(out, exist_ok=True)
    d = e2v2.data(); rng = np.random.default_rng(seed)
    pick = lambda g, n: list(rng.choice(d.index[d.grp == g], min(n, (d.grp == g).sum()), replace=False))
    sub = d.loc[pick("P", 40) + pick("N_gen", 200) + pick("N_dev", 15) + pick("D_dual", 8)].reset_index(drop=True)
    p, _, _ = prgminer_eval.score(sub.seq.tolist()); res = {"prgminer_fpr_N_dev": float((p[sub.grp == "N_dev"] >= .5).mean())}
    # self-contained BLAST table over the subsample (quick mode must not need the full all-vs-all; R08)
    import subprocess, tempfile
    with tempfile.TemporaryDirectory() as td:
        fa = os.path.join(td, "q.fa"); open(fa, "w").write("".join(f">{i}\n{s}\n" for i, s in zip(sub.id, sub.seq)))
        db = os.path.join(td, "db"); subprocess.run(["makeblastdb", "-in", fa, "-dbtype", "prot", "-out", db], check=True, capture_output=True)
        bo = os.path.join(td, "o.tsv"); subprocess.run(["blastp", "-query", fa, "-db", db, "-evalue", "10", "-outfmt", "6", "-max_target_seqs", "500", "-num_threads", "4", "-out", bo], check=True)
        bt = pd.read_csv(bo, sep="\t", header=None, usecols=[0, 1, 11], names=["q", "s", "bits"]); e2v2.e2_cv._BL = bt[bt.q != bt.s].copy()
    f = e2v2.folds(sub, "cluster30", seed, k=3)
    for method in ["pfam_rule", "length_lr", "rf_aacdpc", "svm_cksaap", "esm8m_lr", "blast_nn"]:
        X = e2v2.e2_cv.feats(sub, method) if method != "esm8m_lr" else features.esm_embed(sub.id.tolist(), sub.seq.tolist(), tag="esm8m")
        s = np.zeros(len(sub))
        for k in range(3):
            te = f == k; tr = (~te) & sub.grp.isin(["P", "N_gen"]).values
            s[te] = e2v2.e2_cv.fit_score(method, models.GRIDS.get(method, [{}])[0], None if X is None else X[tr], sub.y[tr].values, None if X is None else X[te], seed, sub[tr], sub[te])
        res[method] = e2v2.tier_metrics(sub, s, f)
    res["e3_smoke"] = {}
    try:
        e3s = e3v2.subset(); e3s = e3s.iloc[:40] if len(e3s) > 40 else e3s
    except Exception as e: res["e3_smoke"] = str(e)
    res["seconds"] = time.time() - t0
    json.dump(res, open(os.path.join(out, "quick_results.json"), "w"), indent=1, default=str); print(json.dumps(res, default=str)[:500])
