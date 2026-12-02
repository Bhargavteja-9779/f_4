#!/usr/bin/env python3
"""R11-9 audit: are labelled receptors (P_imm_exp, N_dev, D_dual; data/processed/rprot_proteins.tsv) members of the PRGdb 4.0 / 5.0
reference R-gene sets? BLASTp (e-value <= 1e-10), hit counted if query coverage >= 80% and identity >= 95/90/70%.
Output: results/audit/ndev_in_prgdb.json (or the path given as argv[1])."""
import os, sys, gzip, json, subprocess, tempfile, pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RAW = os.path.join(ROOT, "data", "raw", "prgdb")
REFS = {"PRGdb4_reference": "ReferenceResistanceGenes.fasta.gz", "PRGdb5_reference": "PRGdb5_ReferenceResistanceGenes.fasta.gz"}
LABELS = ["P_imm_exp", "N_dev", "D_dual"]
def main(out=os.path.join(ROOT, "results", "audit", "ndev_in_prgdb.json")):
    p = pd.read_csv(os.path.join(ROOT, "data", "processed", "rprot_proteins.tsv"), sep="\t"); p = p[p.label.isin(LABELS)]
    seqs = {}
    for h, s in [(l.split()[0][1:], None) if l.startswith(">") else (None, l.strip()) for l in open(os.path.join(ROOT, "data", "processed", "rprot_seqs.fasta"))]:
        if h: cur = h; seqs[cur] = ""
        else: seqs[cur] += s
    R = {"n": {k: int((p.label == k).sum()) for k in LABELS}}
    with tempfile.TemporaryDirectory() as td:
        q = os.path.join(td, "q.fa"); open(q, "w").write("".join(f">{i}\n{seqs[i]}\n" for i in p.id))
        for name, fn in REFS.items():
            db = os.path.join(td, name); fa = db + ".fa"
            open(fa, "w").write(gzip.open(os.path.join(RAW, fn), "rt").read())
            subprocess.run(["makeblastdb", "-in", fa, "-dbtype", "prot", "-out", db], check=True, capture_output=True)
            o = subprocess.run(["blastp", "-query", q, "-db", db, "-evalue", "1e-10", "-max_target_seqs", "50", "-num_threads", "4",
                                "-outfmt", "6 qseqid sseqid pident length qlen"], check=True, capture_output=True, text=True).stdout
            b = pd.DataFrame([l.split("\t") for l in o.strip().splitlines()], columns=["q", "s", "pid", "alen", "qlen"]).astype({"pid": float, "alen": int, "qlen": int})
            b = b[b.alen / b.qlen >= 0.8]; lab = p.set_index("id").label; R[name] = {}
            for T in (95, 90, 70):
                hit = sorted(set(b[b.pid >= T].q)); R[name][f"id{T}_cov80"] = {k: int(v) for k, v in lab.reindex(hit).value_counts().items()}
                R[name][f"id{T}_cov80_Ndev_ids"] = sorted(i for i in hit if lab.get(i) == "N_dev")
    R["note"] = "R11-9: membership of labelled receptors in PRGdb reference sets (BLASTp, e<=1e-10, query coverage >=80%)."
    os.makedirs(os.path.dirname(out), exist_ok=True); json.dump(R, open(out, "w"), indent=1); print(json.dumps({k: R[k] for k in REFS}))
if __name__ == "__main__": main(*sys.argv[1:])
