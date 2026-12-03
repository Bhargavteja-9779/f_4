#!/usr/bin/env python3
"""R08-5: recover the full E3 permutation nulls of the checkpointed runs (rf_aacdpc, esm150m_lr, esm650m_lr; A6 and S-A8) from the
checkpoints committed in git history, finish any remaining permutations from the stored exact RNG state, and check that the
recomputed summary (null mean/q05/q95, p) equals the committed results. Writes the null into results{SUF}.json only if it matches.
Runs before checkpointing existed (length_lr, blast_nn, svm_cksaap, esm8m_lr, esm35m_lr) kept only summaries; their nulls are not recoverable."""
import os, sys, json, subprocess, shutil, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); E3 = os.path.join(ROOT, "results", "runs_v2", "E3")
def git(*a): return subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True, check=True).stdout
def best_ckpt(rel):
    best, bn = None, -1
    for c in git("log", "--all", "--format=%H", "--", rel).split():
        try: d = json.loads(git("show", f"{c}:{rel}"))
        except Exception: continue
        if len(d.get("protocols", {})) != 2: continue
        n = min(len(v.get("null", [])) for v in d["protocols"].values())
        if n > bn: best, bn = d, n
    return best, bn
report = {}
for m in ("rf_aacdpc", "esm150m_lr", "esm650m_lr"):
    for suf, env in (("", {}), ("_dropdom", {"E3_DROP_DOMINANT": "1"})):
        res_p = os.path.join(E3, m, f"results{suf}.json"); committed = json.load(open(res_p))
        if all("null" in committed[p] for p in ("cluster30", "random")): report[m + suf] = "already archived"; continue
        ck, n = best_ckpt(f"results/runs_v2/E3/{m}/checkpoint{suf}.json")
        if ck is None: report[m + suf] = "no checkpoint in history"; continue
        bak = res_p + ".committed"; shutil.move(res_p, bak)
        json.dump(ck, open(os.path.join(E3, m, f"checkpoint{suf}.json"), "w"))
        try:
            subprocess.run([sys.executable, "-m", "rprot.e3v2", m], cwd=ROOT, check=True, env={**os.environ, "PYTHONPATH": "src", **env})
            new = json.load(open(res_p))
            keys = ("obs_seed0", "null_mean", "null_q05", "null_q95", "p_perm_seed0", "n_perm", "fold_auroc_mean")
            diffs = {f"{p}.{k}": (committed[p][k], new[p][k]) for p in ("cluster30", "random") for k in keys if abs(committed[p][k] - new[p][k]) > 1e-9}
            if diffs: shutil.move(bak, res_p); report[m + suf] = dict(status="MISMATCH, committed results kept", from_ckpt=n, diffs=diffs)
            else:
                for p in ("cluster30", "random"): committed[p]["null"] = new[p]["null"]
                json.dump(committed, open(res_p, "w"), indent=1); os.remove(bak); report[m + suf] = dict(status="reproduced exactly; null archived", resumed_from=n)
        except Exception as e:
            if os.path.exists(bak): shutil.move(bak, res_p)
            report[m + suf] = f"error {e}"
        ck_p = os.path.join(E3, m, f"checkpoint{suf}.json")
        if os.path.exists(ck_p): os.remove(ck_p)
json.dump(report, open(os.path.join(ROOT, "results", "audit", "e3_null_archive.json"), "w"), indent=1); print(json.dumps(report, indent=1))
