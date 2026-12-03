"""E7 (amendment A12): function-transfer horizon for immune vs developmental plant receptors.
Identity-capped leave-one-out: each query is scored only from reference receptors with identity < cap."""
import os, re, sys, json, subprocess
import numpy as np, pandas as pd
from rprot import sets, features
OUT = os.path.join(sets.ROOT, "results", "runs_v2", "E7"); os.makedirs(OUT, exist_ok=True)
CAPS = [100, 90, 80, 70, 60, 50, 40, 35, 30, 25, 20]
ESM = {"esm8m": "facebook/esm2_t6_8M_UR50D", "esm35m": "facebook/esm2_t12_35M_UR50D",
       "esm150m": "facebook/esm2_t30_150M_UR50D", "esm650m": "facebook/esm2_t33_650M_UR50D"}
NONRD = re.compile(r"H(.)D[LIVMFAC]K[A-Z]{2}N")


def receptor_set():
    d = sets.load_benchmark()
    s = d[d.label.isin(["P_imm_exp", "N_dev"]) & ~d.arch.isin(["none", "NLR", "TIR-only"])].copy()
    s["y"] = (s.label == "P_imm_exp").astype(int)
    return s.reset_index(drop=True)


def blast_identity(s):
    """Pairwise identity matrix (best HSP covering >= 50% of the shorter sequence) and bitscore matrix."""
    p = os.path.join(OUT, "allvsall.tsv")
    if not os.path.exists(p):
        fa = os.path.join(OUT, "set.fasta")
        with open(fa, "w") as f: [f.write(f">{i}\n{q}\n") for i, q in zip(s.id, s.seq)]
        subprocess.run(["makeblastdb", "-in", fa, "-dbtype", "prot", "-out", os.path.join(OUT, "setdb")], check=True, capture_output=True)
        subprocess.run(["blastp", "-query", fa, "-db", os.path.join(OUT, "setdb"), "-evalue", "10", "-max_target_seqs", "500",
                        "-num_threads", str(os.cpu_count()), "-outfmt", "6 qseqid sseqid pident length qstart qend sstart send evalue bitscore",
                        "-out", p], check=True)
    m = pd.read_csv(p, sep="\t", header=None, names="q s pid len qs qe ss se ev bit".split(), dtype={"q": str, "s": str})
    ix = {i: k for k, i in enumerate(s.id)}; L = s.seq.str.len().values; n = len(s)
    ID = np.zeros((n, n)); BIT = np.zeros((n, n))
    for r in m.itertuples():
        a, b = ix[r.q], ix[r.s]
        if a == b: continue
        BIT[a, b] = max(BIT[a, b], r.bit)
        cov = min(r.qe - r.qs + 1, r.se - r.ss + 1) / min(L[a], L[b])
        if cov >= 0.5: ID[a, b] = max(ID[a, b], r.pid)
    ID = np.maximum(ID, ID.T); BIT = np.maximum(BIT, BIT.T)
    return ID, BIT


def embeddings(s, tag):
    return features.esm_embed(s.id.tolist(), s.seq.tolist(), model_name=ESM[tag], tag=f"e7_{tag}")


def nonrd(seq):
    m = [x.group(1) for x in NONRD.finditer(seq)]
    return np.nan if not m else float(all(c != "R" for c in m))


def domain_segments(s):
    """Ectodomain and kinase-domain subsequences (A12 addendum)."""
    dt = os.path.join(sets.INT, "labelled.domtbl"); kin = {}
    with open(dt) as f:
        for line in f:
            if line.startswith("#"): continue
            c = line.split()
            if c[3] in ("Pkinase", "PK_Tyr_Ser-Thr"):
                a, b = int(c[19]), int(c[20]); p = kin.get(c[0])
                kin[c[0]] = (min(a, p[0]), max(b, p[1])) if p else (a, b)
    ecto, kd = [], []
    for i, q in zip(s.id, s.seq):
        if i in kin:
            a, b = kin[i]; ecto.append(q[:max(a - 1 - 50, 30)]); kd.append(q[a - 1:b])
        else:
            ecto.append(q[:max(len(q) - 60, 30)]); kd.append("")
    return ecto, kd


def segment_embeddings(s, tag):
    ecto, kd = domain_segments(s)
    Ee = features.esm_embed([f"{i}|ecto" for i in s.id], ecto, model_name=ESM[tag], tag=f"e7seg_{tag}")
    has = [bool(k) for k in kd]
    Ek = np.zeros_like(Ee)
    if any(has):
        Ek[has] = features.esm_embed([f"{i}|kin" for i, h in zip(s.id, has) if h], [k for k in kd if k], model_name=ESM[tag], tag=f"e7seg_{tag}")
    return Ee, Ek, np.array(has)


if __name__ == "__main__":
    s = receptor_set(); print("E7 set", len(s), s.y.sum(), "immune", s.arch.value_counts().to_dict(), flush=True)
    ID, BIT = blast_identity(s); np.savez_compressed(os.path.join(OUT, "identity.npz"), ID=ID, BIT=BIT, ids=s.id.values)
    print("blast done", flush=True)
    for tag in (sys.argv[1:] or list(ESM)):
        if tag.startswith("seg_"): segment_embeddings(s, tag[4:]); print("embedded segments", tag[4:], flush=True)
        else: embeddings(s, tag); print("embedded", tag, flush=True)
