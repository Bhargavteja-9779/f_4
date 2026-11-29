"""E1/E4: evaluate the released PRGminer Phase I/II TFLite models (no retraining)."""
import os, sys, json, time, platform
import numpy as np, pandas as pd
from rprot import sets
EXT = os.path.join(sets.ROOT, "external", "PRGminer")
PRG_COMMIT = "15322bf61fc08bc8efcc534a60fc4f134f00981b"

def load_prgminer():
    sys.path.insert(0, EXT)
    from PRGminer import utils as pu, model as pm
    p1 = pm.load_model_safely(os.path.join(EXT, "PRGminer", "models", "prgminer_phase1.tflite"))
    p2 = pm.load_model_safely(os.path.join(EXT, "PRGminer", "models", "prgminer_phase2.tflite"))
    labels2 = json.load(open(os.path.join(EXT, "PRGminer", "models", "model_manifest.json")))["models"]["phase2"]["labels"]
    return pu, p1, p2, labels2

def score(seqs, batch=256):
    pu, p1, p2, labels2 = load_prgminer()
    X = np.array([pu.DPC(s) for s in seqs], dtype=np.float32)
    t0 = time.time(); pr1 = p1.predict(X, batch_size=batch); t1 = time.time()
    pr2 = p2.predict(X, batch_size=batch)
    return pr1[:, 0], np.array(labels2)[pr2.argmax(1)], (t1 - t0) / len(seqs) * 1000

def main(release=False, reason=""):
    """Development rows only by default. Locked-test rows, PRGdb external and the proteome run only with release=True."""
    out = os.path.join(sets.ROOT, "results", "runs", "E1_prgminer", "released_v0.2.0" + ("_release" if release else "_dev"))
    os.makedirs(out, exist_ok=True)
    if os.path.exists(os.path.join(out, "DONE")): print("E1 done; skip"); return
    b = sets.load_benchmark()
    if release:
        if not reason: raise SystemExit("release evaluation requires a reason")
        from rprot.access_log import log_access
        log_access("E1 PRGminer on locked-test rows + PRGdb external + Arabidopsis proteome", reason)
        todo = [("benchmark_locked", b[b.locked]), ("prgdb", sets.prgdb_external(b)), ("arabidopsis", sets.arabidopsis_proteome().rename(columns={"acc": "id"}))]
    else:
        todo = [("benchmark_dev", b[~b.locked])]
    frames = []
    for name, df in todo:
        p, c2, ms = score(df.seq.tolist())
        f = df.drop(columns=["seq"]).copy(); f["prg_p_R"] = p; f["prg_call_R"] = p >= 0.5; f["prg_class2"] = c2; f["set"] = name
        f.to_csv(os.path.join(out, f"predictions_{name}.csv.gz"), index=False); frames.append((name, len(f), ms))
    json.dump({"prgminer_commit": PRG_COMMIT, "sets": frames, "threshold": 0.5, "python": platform.python_version(),
               "cpu": platform.processor() or platform.machine(), "n_cpu": os.cpu_count()}, open(os.path.join(out, "meta.json"), "w"), indent=1)
    open(os.path.join(out, "DONE"), "w").write("ok\n")
    print(frames)

if __name__ == "__main__":
    import argparse
    a = argparse.ArgumentParser(); a.add_argument("--release", action="store_true"); a.add_argument("--reason", default="")
    x = a.parse_args(); main(x.release, x.reason)
