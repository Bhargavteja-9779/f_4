"""Load the frozen benchmark (PREREGISTRATION.md) and derived sets."""
import os, subprocess, gzip
import numpy as np, pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROC, INT, RAW = (os.path.join(ROOT, "data", d) for d in ("processed", "interim", "raw"))
SEED = 20261129
GRP = {"P_refplantnlr": "P", "P_imm_exp": "P", "N_dev": "N_dev", "N_gen": "N_gen", "D_dual": "D_dual"}
VERSION = "v2"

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
    """Benchmark v2 (amendments A1/A2): no locked partition; D_dual scored but never trained; N_gen_len = exactly one
    length-decile-matched generic negative per positive (without replacement; neighbouring deciles if a decile is exhausted)."""
    d = pd.read_csv(os.path.join(PROC, "rprot_proteins.tsv"), sep="\t")
    seqs = read_fasta(os.path.join(PROC, "rprot_seqs.fasta"))
    d = d[~d.exact_dup_of_other & d.label.isin(GRP)].copy()
    d["seq"] = d.id.map(seqs); d["grp"] = d.label.map(GRP); d["y"] = (d.grp == "P").astype(int)
    d["locked"] = False
    d["matched_sub"] = d.arch.isin(["LRR-RLK", "LRR-RLP"]) & d.label.isin(["P_imm_exp", "N_dev"])
    d = d.sort_values("id").reset_index(drop=True)
    d["N_gen_len"] = False
    rng = np.random.default_rng(SEED)
    edges = np.quantile(d.loc[d.y == 1, "length"], np.linspace(0, 1, 11)); edges[0], edges[-1] = 0, np.inf
    pos = d[d.y == 1]; neg = d[d.grp == "N_gen"]
    pb = np.clip(np.searchsorted(edges, pos.length, side="right") - 1, 0, 9); nb = np.clip(np.searchsorted(edges, neg.length, side="right") - 1, 0, 9)
    avail = {b: list(rng.permutation(neg.index[nb == b])) for b in range(10)}
    for b in pb:
        for off in [0, -1, 1, -2, 2, -3, 3, -4, 4, -5, 5, -6, 6, -7, 7, -8, 8, -9, 9]:
            bb = b + off
            if 0 <= bb <= 9 and avail[bb]: d.loc[avail[bb].pop(), "N_gen_len"] = True; break
    return d

def prgdb_external(bench, version=5, max_id=0.40):
    """PRGdb reference R genes. v5 (A2): only entries absent from PRGdb 4.0 (by sequence), identity = best hit without coverage filter."""
    AA = set("ACDEFGHIKLMNPQRSTVWY"); cl = lambda v: "".join(c for c in v.upper() if c in AA)
    s5 = {k: cl(v) for k, v in read_fasta(os.path.join(RAW, "prgdb", "PRGdb5_ReferenceResistanceGenes.fasta.gz")).items()}
    s4 = {cl(v) for v in read_fasta(os.path.join(RAW, "prgdb", "ReferenceResistanceGenes.fasta.gz")).values()}
    seqs = s5 if version == 5 else {k: v for k, v in s5.items() if v in s4}
    q = os.path.join(INT, f"prgdb{version}.fasta"); t = os.path.join(INT, "bench_all_v2.fasta"); out = os.path.join(INT, f"prgdb{version}_vs_bench_v2.m8")
    if not os.path.exists(out):
        with open(q, "w") as f: [f.write(f">{k}\n{v}\n") for k, v in seqs.items()]
        with open(t, "w") as f: [f.write(f">{a}\n{s_}\n") for a, s_ in zip(bench.id, bench.seq)]
        subprocess.run(["mmseqs", "easy-search", q, t, out, os.path.join(INT, "tmp_s2"), "-s", "7.5", "--threads", "4", "-v", "1"], check=True)
    m = pd.read_csv(out, sep="\t", header=None, dtype={0: str, 1: str}) if os.path.getsize(out) else pd.DataFrame(columns=range(12))
    maxid = m.groupby(0)[2].max() if len(m) else pd.Series(dtype=float)
    ext = pd.DataFrame({"id": list(seqs), "seq": list(seqs.values())})
    ext["in_prgdb4"] = ext.seq.isin(s4)
    ext["max_id_to_bench"] = ext.id.map(maxid).fillna(0.0)
    ext["keep"] = (~ext.in_prgdb4) & (ext.max_id_to_bench < max_id) & (ext.seq.str.len() >= 50)
    ext["keep90"] = (~ext.in_prgdb4) & (ext.max_id_to_bench < 0.90) & (ext.seq.str.len() >= 50)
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
