"""Load the frozen benchmark (PREREGISTRATION.md) and derived sets."""
import os, subprocess, gzip
import numpy as np, pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROC, INT, RAW = (os.path.join(ROOT, "data", d) for d in ("processed", "interim", "raw"))
SEED = 20261129
GRP = {"P_refplantnlr": "P", "P_imm_exp": "P", "N_dev": "N_dev", "N_gen": "N_gen"}

def read_fasta(path):
    op = gzip.open if path.endswith(".gz") else open
    out, h, s = {}, None, []
    with op(path, "rt") as f:
        for line in f:
            line = line.rstrip()
            if line.startswith(">"):
                if h: out[h] = "".join(s)
                h, s = line[1:].split()[0], []
            else: s.append(line)
    if h: out[h] = "".join(s)
    return out

def load_benchmark():
    d = pd.read_csv(os.path.join(PROC, "rprot_proteins.tsv"), sep="\t")
    seqs = read_fasta(os.path.join(PROC, "rprot_seqs.fasta"))
    d = d[~d.exact_dup_of_other & d.label.isin(GRP)].copy()
    d["seq"] = d.id.map(seqs); d["grp"] = d.label.map(GRP); d["y"] = (d.grp == "P").astype(int)
    locked = set(open(os.path.join(ROOT, "data", "splits", "locked_test_clusters.txt")).read().split())
    d["locked"] = d.clu30.isin(locked)
    # N_gen_len: one length-decile-matched generic negative per positive (pre-registered), drawn from N_gen within the same partition
    d["N_gen_len"] = False
    rng = np.random.default_rng(SEED)
    edges = np.quantile(d.loc[d.y == 1, "length"], np.linspace(0, 1, 11)); edges[0], edges[-1] = 0, np.inf
    for part in (False, True):
        pos = d[(d.y == 1) & (d.locked == part)]; neg = d[(d.grp == "N_gen") & (d.locked == part)]
        pb = np.clip(np.searchsorted(edges, pos.length, side="right") - 1, 0, 9); nb = np.clip(np.searchsorted(edges, neg.length, side="right") - 1, 0, 9)
        for b in range(10):
            k = int((pb == b).sum()); cand = neg.index[nb == b]
            if k and len(cand): d.loc[rng.choice(cand, size=min(k, len(cand)), replace=False), "N_gen_len"] = True
    return d.reset_index(drop=True)

def prgdb_external(bench):
    """PRGdb reference R genes with <90% identity (cov 0.5) to any benchmark sequence."""
    fa = os.path.join(RAW, "prgdb", "ReferenceResistanceGenes.fasta.gz"); seqs = read_fasta(fa)
    q = os.path.join(INT, "prgdb.fasta"); t = os.path.join(INT, "bench_all.fasta"); out = os.path.join(INT, "prgdb_vs_bench.m8")
    AA = set("ACDEFGHIKLMNPQRSTVWY")
    seqs = {k: "".join(c for c in v.upper() if c in AA) for k, v in seqs.items()}
    if not os.path.exists(out):
        with open(q, "w") as f: [f.write(f">{k}\n{v}\n") for k, v in seqs.items()]
        with open(t, "w") as f: [f.write(f">{a}\n{s}\n") for a, s in zip(bench.id, bench.seq)]
        subprocess.run(["mmseqs", "easy-search", q, t, out, os.path.join(INT, "tmp_s"), "--min-seq-id", "0.0", "-c", "0.5", "-s", "7.5", "--threads", "4", "-v", "1"], check=True)
    m = pd.read_csv(out, sep="\t", header=None) if os.path.getsize(out) else pd.DataFrame(columns=range(12))
    maxid = m.groupby(0)[2].max() if len(m) else pd.Series(dtype=float)
    ext = pd.DataFrame({"id": list(seqs), "seq": list(seqs.values())})
    ext["max_id_to_bench"] = ext.id.map(maxid).fillna(0.0)
    ext["keep"] = ext.max_id_to_bench < 0.90
    return ext

def arabidopsis_proteome():
    p = os.path.join(PROC, "arabidopsis_longest_isoform.tsv")
    if os.path.exists(p): return pd.read_csv(p, sep="\t")
    rows = []; h = None; s = []
    with gzip.open(os.path.join(RAW, "uniprot", "arabidopsis_UP000006548.fasta.gz"), "rt") as f:
        for line in f:
            line = line.rstrip()
            if line.startswith(">"):
                if h: rows.append((h, "".join(s)))
                h, s = line[1:], []
            else: s.append(line)
    if h: rows.append((h, "".join(s)))
    import re
    df = pd.DataFrame([(r[0].split("|")[1], (re.findall(r"GN=(\S+)", r[0]) or [r[0].split("|")[1]])[0], r[1]) for r in rows], columns=["acc", "gene", "seq"])
    AA = set("ACDEFGHIKLMNPQRSTVWY"); df["seq"] = df.seq.map(lambda x: "".join(c for c in x.upper() if c in AA)); df["length"] = df.seq.str.len()
    df = df.sort_values("length", ascending=False).drop_duplicates("gene").reset_index(drop=True)
    df.to_csv(p, sep="\t", index=False); return df
