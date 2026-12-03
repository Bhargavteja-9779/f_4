#!/usr/bin/env python3
"""Pre-registered secondary outcomes (PREREGISTRATION Metrics: inference time, parameters) -> results/audit/timing.json.
(a) E2 cross-validation wall time per method (mean over seeds, cluster-disjoint; training + scoring on the full benchmark), from
    the committed metrics.json files.
(b) Released PRGminer wall time per proteome and per 1,000 proteins, from the committed E5 summaries, plus its model-file size.
(c) Parameter count / model size of each retrained method (analytic or from the fitted model).
(d) ESM2 embedding throughput on CPU (sequences/second), measured once on a 40-sequence sample, used to bound proteome-scale cost.
Timings are wall-clock on the recording machine (4 CPU, no GPU); env.json files record the hardware."""
import os, sys, json, glob, time, numpy as np, pandas as pd
sys.path.insert(0, "src")
from rprot import sets
T = {}
# (a) E2 CV wall time
e2 = {}
for m in ("pfam_rule", "length_lr", "blast_nn", "rf_aacdpc", "svm_cksaap", "esm8m_lr", "esm35m_lr"):
    ss = [json.load(open(f))["seconds"] for f in glob.glob(f"results/runs_v2/E2/{m}/cluster30/seed_*/metrics.json")]
    if ss: e2[m] = dict(cv_seconds_mean=float(np.mean(ss)), n_seeds=len(ss))
T["e2_cv_seconds"] = e2
# (b) PRGminer per proteome
pr = {}
for f in sorted(glob.glob("results/runs_v2/E5/*/summary.json")):
    d = json.load(open(f)); sp = d["species"]; n = d["n_proteins"]
    if "prgminer_seconds" in d: pr[sp] = dict(n_proteins=int(n), seconds=float(d["prgminer_seconds"]), ms_per_1000=1000 * float(d["prgminer_seconds"]) / n * 1000)
T["prgminer_per_proteome"] = pr
T["prgminer_ms_per_1000_range"] = [min(v["ms_per_1000"] for v in pr.values()), max(v["ms_per_1000"] for v in pr.values())] if pr else None
# (c) parameters / model size
ESM_PARAMS = {"esm8m_lr": 7_500_000, "esm35m_lr": 34_000_000, "esm150m_lr": 148_000_000, "esm650m_lr": 650_000_000}
params = dict(pfam_rule="0 (untrained domain rule)", length_lr="2 (logistic on log length)", blast_nn="0 (nearest-neighbour bitscore)",
              rf_aacdpc="500 trees on 800 composition features", svm_cksaap="RBF SVM, support vectors on 9,600 CKSAAP features")
for m, p in ESM_PARAMS.items(): params[m] = f"{p:,} (frozen ESM2 encoder) + logistic head"
T["parameters"] = params
# model file sizes (released PRGminer)
prg = "external/PRGminer/PRGminer"
sizes = {}
for root, _, files in os.walk(prg):
    for fn in files:
        if fn.endswith((".h5", ".keras", ".hdf5", ".pt", ".pb", ".joblib", ".pkl")):
            sizes[os.path.relpath(os.path.join(root, fn), prg)] = round(os.path.getsize(os.path.join(root, fn)) / 1e6, 1)
T["prgminer_model_files_mb"] = sizes
# (d) ESM2 embedding throughput on CPU (bound proteome-scale cost of the embedding methods)
if "--esm-throughput" in sys.argv:
    from rprot import features
    b = sets.load_benchmark(); samp = b.sample(40, random_state=0)
    tp = {}
    MODELS = (("esm8m", "facebook/esm2_t6_8M_UR50D"), ("esm35m", "facebook/esm2_t12_35M_UR50D"),
              ("esm150m", "facebook/esm2_t30_150M_UR50D"), ("esm650m", "facebook/esm2_t33_650M_UR50D"))
    from transformers import AutoModel, AutoTokenizer   # pre-load weights so download time is not timed (R06-2)
    for _, model in MODELS: AutoModel.from_pretrained(model, revision=features.ESM_REVISIONS.get(model)); AutoTokenizer.from_pretrained(model, revision=features.ESM_REVISIONS.get(model))
    for tag, model in MODELS:
        import shutil; cp = os.path.join(features.CACHE, f"{tag}.npz")
        t0 = time.time(); features.esm_embed(samp.id.tolist(), samp.seq.tolist(), model_name=model, tag=tag + "_timing"); dt = time.time() - t0
        tp[tag] = dict(seconds_for_40=round(dt, 1), seq_per_sec=round(40 / dt, 2))
        for e in glob.glob(os.path.join(features.CACHE, f"{tag}_timing.npz")): os.remove(e)
    T["esm_throughput_cpu"] = tp
    T["esm_throughput_conditions"] = dict(cpus=os.cpu_count(), omp_threads=os.environ.get("OMP_NUM_THREADS"), note="idle machine, weights pre-downloaded; includes model load from local cache")
    T["esm_note"] = "ESM2 embeddings are computed once per protein; proteome-scale cost = n_proteins / seq_per_sec on CPU (minutes to a few hours for a 40,000-protein proteome), far above PRGminer's seconds."
os.makedirs("results/audit", exist_ok=True); json.dump(T, open("results/audit/timing.json", "w"), indent=1); print(json.dumps({k: T[k] for k in ("e2_cv_seconds", "prgminer_ms_per_1000_range", "prgminer_model_files_mb")}, indent=1))
