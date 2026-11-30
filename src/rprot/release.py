"""Release evaluation (locked test, PRGdb external, Arabidopsis proteome). Every call is logged in results/test_access_log.csv."""
import os, json, subprocess, numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score
from rprot import sets, e2_cv, e3, models, features, prgminer_eval
from rprot.access_log import log_access
OUT = os.path.join(sets.ROOT, "results", "release")

def _feats_any(df, method):
    return e2_cv.feats(df, method) if method not in ("pfam_rule", "blast_nn") else None

def _blast_score(train, test, tag):
    fa_tr, fa_te = os.path.join(sets.INT, f"{tag}_tr.fasta"), os.path.join(sets.INT, f"{tag}_te.fasta")
    for fa, df in ((fa_tr, train), (fa_te, test)):
        with open(fa, "w") as f: [f.write(f">{i}\n{s}\n") for i, s in zip(df.id, df.seq)]
    db = os.path.join(sets.INT, f"{tag}_db"); out = os.path.join(sets.INT, f"{tag}.blastp.tsv")
    subprocess.run(["makeblastdb", "-in", fa_tr, "-dbtype", "prot", "-out", db], check=True, capture_output=True)
    subprocess.run(["blastp", "-query", fa_te, "-db", db, "-evalue", "10", "-outfmt", "6", "-max_target_seqs", "500", "-num_threads", "4", "-out", out], check=True)
    t = pd.read_csv(out, sep="\t", header=None, usecols=[0, 1, 11], names=["q", "s", "bits"]) if os.path.getsize(out) else pd.DataFrame(columns=["q", "s", "bits"])
    lab = dict(zip(train.id, train.y)); t["y"] = t.s.map(lab)
    pos = t[t.y == 1].groupby("q").bits.max(); neg = t[t.y == 0].groupby("q").bits.max()
    return (test.id.map(pos).fillna(0) - test.id.map(neg).fillna(0)).values

def fit_full_and_score(method, train, tests, seed=0, tag="rel"):
    cfg = json.load(open(os.path.join(e2_cv.OUT, method, "cluster30", "tuning.json")))["best"] if method not in ("pfam_rule",) else {}
    if method == "pfam_rule": return {k: (v.arch != "none").astype(float).values for k, v in tests.items()}
    if method == "blast_nn": return {k: _blast_score(train, v, f"{tag}_{k}") for k, v in tests.items()}
    Xtr = e2_cv.feats(train, method)
    if method == "dpccnn": m = models.DPCCNN(cfg, seed).fit(Xtr, train.y.values); return {k: m.score(e2_cv.feats(v, method)) for k, v in tests.items()}
    m = models.make_sklearn(method, cfg, seed).fit(Xtr, train.y.values)
    return {k: models.sk_score(m, e2_cv.feats(v, method)) for k, v in tests.items()}

def run(reason, methods):
    os.makedirs(OUT, exist_ok=True)
    log_access(f"RELEASE: E1 PRGminer + E2 methods {methods} + E3 on locked test; PRGdb external; Arabidopsis proteome", reason)
    prgminer_eval.main(release=True, reason=reason)
    b = sets.load_benchmark(); dev, lock = b[~b.locked].reset_index(drop=True), b[b.locked].reset_index(drop=True)
    ext = sets.prgdb_external(b); ext = ext[ext.keep].reset_index(drop=True); ext["y"] = 1
    ext["length"] = ext.seq.str.len(); ext["arch"] = "unknown"
    train = dev[dev.grp != "N_dev"].reset_index(drop=True)
    rows = []
    for method in methods:
        if method == "pfam_rule": continue
        sc = fit_full_and_score(method, train, {"locked": lock, "prgdb": ext})
        pd.DataFrame({"id": lock.id, "score": sc["locked"]}).to_csv(os.path.join(OUT, f"E2_{method}_locked.csv.gz"), index=False)
        pd.DataFrame({"id": ext.id, "score": sc["prgdb"]}).to_csv(os.path.join(OUT, f"E2_{method}_prgdb.csv.gz"), index=False)
        m = e2_cv.tier_metrics(lock, sc["locked"])
        thr = np.quantile(sc["locked"][(lock.grp == "N_gen").values], 0.95)
        m["prgdb_sens_at_spec95_Ngen"] = float((sc["prgdb"] > thr).mean()); m["method"] = method; rows.append(m)
        print("release", method, {k: round(v, 3) for k, v in m.items() if isinstance(v, float)}, flush=True)
    pd.DataFrame(rows).to_csv(os.path.join(OUT, "E2_locked_metrics.csv"), index=False)
    # E3 on locked subset
    s_dev, s_lock = e3.subset(dev), e3.subset(lock); r3 = []
    for method in e3.METHODS:
        cfg = json.load(open(os.path.join(e3.OUT, method, "tuning.json")))["best"]
        if method == "blast_nn": sc = _blast_score(s_dev, s_lock, "e3rel")
        else:
            X = e2_cv.feats(s_dev, method); mm = models.make_sklearn(method, cfg, 0).fit(X, s_dev.y.values); sc = models.sk_score(mm, e2_cv.feats(s_lock, method))
        pd.DataFrame({"id": s_lock.id, "y": s_lock.y, "score": sc}).to_csv(os.path.join(OUT, f"E3_{method}_locked.csv.gz"), index=False)
        r3.append(dict(method=method, n_pos=int(s_lock.y.sum()), n_neg=int((1 - s_lock.y).sum()), auroc=float(roc_auc_score(s_lock.y, sc)) if s_lock.y.nunique() == 2 else None))
    pd.DataFrame(r3).to_csv(os.path.join(OUT, "E3_locked_metrics.csv"), index=False); print(r3)
    e4_arabidopsis()

def e4_arabidopsis():
    """Architecture of every Arabidopsis protein (same HMM subset/rules as the benchmark) joined to released-PRGminer calls."""
    from rprot import build_sets
    ara = sets.arabidopsis_proteome(); fa = os.path.join(sets.INT, "arabidopsis.fasta")
    with open(fa, "w") as f: [f.write(f">{a}\n{s}\n") for a, s in zip(ara.acc, ara.seq)]
    hits = build_sets.hmmsearch(fa, "arabidopsis")
    ara["arch"] = [build_sets.architecture(hits.get(a), s) for a, s in zip(ara.acc, ara.seq)]
    pr = pd.read_csv(os.path.join(sets.ROOT, "results", "runs", "E1_prgminer", "released_v0.2.0_release", "predictions_arabidopsis.csv.gz"))
    ara = ara.drop(columns=["seq"]).merge(pr[["id", "prg_p_R", "prg_call_R"]], left_on="acc", right_on="id")
    ara.to_csv(os.path.join(OUT, "E4_arabidopsis.csv.gz"), index=False); return ara
