"""E1 v2: released PRGminer on the v2 benchmark (all labelled proteins incl. D_dual and unlabelled receptors).
E4 v2: Arabidopsis proteome re-annotated with v2 architecture rules (adds cytoplasmic-kinase class); PRGminer scores reused from
the v1 run (same model, same sequences)."""
import os, json, numpy as np, pandas as pd
from rprot import sets, prgminer_eval, build_sets
OUT = os.path.join(sets.ROOT, "results", "runs_v2")
def e1():
    d = sets.load_benchmark(); p, c2, ms = prgminer_eval.score(d.seq.tolist())
    o = d.drop(columns=["seq"]).copy(); o["prg_p_R"] = p; o["prg_call_R"] = p >= 0.5; o["prg_class2"] = c2
    os.makedirs(os.path.join(OUT, "E1"), exist_ok=True); o.to_csv(os.path.join(OUT, "E1", "predictions_benchmark_v2.csv.gz"), index=False)
    u = pd.read_csv(os.path.join(sets.PROC, "rprot_proteins.tsv"), sep="\t"); u = u[(u.label == "U_receptor_unlabelled") & ~u.exact_dup_of_other]
    seqs = sets.read_fasta(os.path.join(sets.PROC, "rprot_seqs.fasta")); pu, cu, _ = prgminer_eval.score([seqs[i] for i in u.id])
    u = u.assign(prg_p_R=pu, prg_call_R=pu >= 0.5, prg_class2=cu); u.to_csv(os.path.join(OUT, "E1", "predictions_unlabelled_receptors_v2.csv.gz"), index=False)
    print("E1 v2", o.groupby("grp").prg_call_R.agg(["sum", "count"]).to_dict(), "unlabelled receptors called", int(u.prg_call_R.sum()), len(u))
def e4():
    ara = sets.arabidopsis_proteome(); fa = os.path.join(sets.INT, "arabidopsis.fasta")
    if not os.path.exists(fa):
        with open(fa, "w") as f: [f.write(f">{a}\n{s}\n") for a, s in zip(ara.acc, ara.seq)]
    hits = build_sets.hmmsearch(fa, "arabidopsis")
    ara["arch"] = [build_sets.architecture(hits.get(a), s) for a, s in zip(ara.acc, ara.seq)]
    pr = pd.read_csv(os.path.join(sets.ROOT, "results", "runs", "E1_prgminer", "released_v0.2.0_release", "predictions_arabidopsis.csv.gz"))
    ara = ara.drop(columns=["seq"]).merge(pr[["id", "prg_p_R", "prg_call_R", "prg_class2"]], left_on="acc", right_on="id")
    os.makedirs(os.path.join(OUT, "E4"), exist_ok=True); ara.to_csv(os.path.join(OUT, "E4", "arabidopsis_v2.csv.gz"), index=False)
    print("E4 v2", ara.groupby("arch").prg_call_R.agg(["sum", "count"]).to_dict())
if __name__ == "__main__":
    e1(); e4()
