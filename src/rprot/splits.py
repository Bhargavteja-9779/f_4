"""Locked-test assignment (PREREGISTRATION amendment A1, item 2): v1-locked proteins stay locked; new proteins in a v2 clu30 cluster that
contains a v1-locked protein are locked; remaining clusters without any v1 protein are drawn greedily (seed 20261129) until ~20% of
proteins per group. Writes data/splits/locked_test_ids.txt (protein ids) and locked_test_clusters.txt (v2 clu30 ids)."""
import os, numpy as np, pandas as pd
from rprot import sets
def make():
    d = pd.read_csv(os.path.join(sets.PROC, "rprot_proteins.tsv"), sep="\t")
    d = d[~d.exact_dup_of_other & d.label.isin(["P_refplantnlr", "P_imm_exp", "N_dev", "N_gen", "D_dual"])].copy()
    d["grp"] = d.label.map({"P_refplantnlr": "P", "P_imm_exp": "P", "N_dev": "N_dev", "N_gen": "N_gen", "D_dual": "D_dual"})
    v1 = pd.read_csv(os.path.join(sets.PROC, "v1", "rprot_proteins.tsv"), sep="\t")
    v1locked_cl = set(open(os.path.join(sets.PROC, "v1", "locked_test_clusters.txt")).read().split())
    v1_locked_ids = set(v1.id[v1.clu30.isin(v1locked_cl)])
    v1_ids = set(v1.id)
    locked_cl = set(d.clu30[d.id.isin(v1_locked_ids)])
    new_cl = d.groupby("clu30").id.apply(lambda s: not (set(s) & v1_ids))
    rng = np.random.default_rng(sets.SEED); size = d.groupby("clu30").size(); maj = d.groupby("clu30").grp.agg(lambda s: s.value_counts().index[0])
    for g in ["P", "N_dev", "N_gen", "D_dual"]:
        target = 0.2 * (d.grp == g).sum(); tot = d[(d.grp == g) & d.clu30.isin(locked_cl)].shape[0]
        cand = np.array(sorted(c for c in maj.index[(maj == g)] if new_cl[c] and c not in locked_cl)); rng.shuffle(cand)
        for c in cand:
            if tot >= target: break
            if tot + size[c] > 1.5 * target and tot > 0: continue
            locked_cl.add(c); tot += size[c]
    open(os.path.join(sets.ROOT, "data", "splits", "locked_test_clusters.txt"), "w").write("\n".join(sorted(locked_cl)) + "\n")
    ids = sorted(d.id[d.clu30.isin(locked_cl)])
    open(os.path.join(sets.ROOT, "data", "splits", "locked_test_ids.txt"), "w").write("\n".join(ids) + "\n")
    lk = d.clu30.isin(locked_cl)
    return {"locked_by_label": d[lk].label.value_counts().to_dict(), "dev_by_label": d[~lk].label.value_counts().to_dict(),
            "v1_locked_now_dev": int(len(v1_locked_ids & set(d.id[~lk])))}
if __name__ == "__main__":
    print(make())
