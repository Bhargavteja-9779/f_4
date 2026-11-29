"""Build the R-protein evaluation benchmark (pre-registered definitions; see experiments/PREREGISTRATION.md).
Outputs (committed, small): data/processed/rprot_proteins.tsv, data/processed/rprot_seqs.fasta,
data/processed/arabidopsis_proteome.tsv; plus intermediate hmmsearch/mmseqs files in data/interim/ (ignored).
"""
import os, re, gzip, subprocess, hashlib, json
import numpy as np, pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW, PROC, INT = (os.path.join(ROOT, "data", d) for d in ("raw", "processed", "interim"))
for d in (PROC, INT): os.makedirs(d, exist_ok=True)
SEED = 20261129
HMMS = {  # receptor-relevant Pfam families (Pfam 39.0)
 "PF00931": "NB-ARC", "PF01582": "TIR", "PF13676": "TIR_2", "PF18052": "Rx_N", "PF05659": "RPW8",
 "PF00560": "LRR_1", "PF12799": "LRR_4", "PF13855": "LRR_8", "PF08263": "LRRNT_2", "PF13516": "LRR_6",
 "PF00069": "Pkinase", "PF07714": "PK_Tyr_Ser-Thr", "PF01476": "LysM", "PF01453": "B_lectin", "PF00139": "Lectin_legB",
 "PF00954": "S_locus_glycop", "PF08276": "PAN_2", "PF13947": "GUB_WAK_bind", "PF14380": "WAK_assoc", "PF07645": "EGF_CA",
 "PF11721": "Malectin", "PF12819": "Malectin_like", "PF01657": "Stress-antifung"}
AA = set("ACDEFGHIKLMNPQRSTVWY")

def read_fasta(path):
    op = gzip.open if path.endswith(".gz") else open
    out, h, s = [], None, []
    with op(path, "rt") as f:
        for line in f:
            line = line.rstrip()
            if line.startswith(">"):
                if h: out.append((h, "".join(s)))
                h, s = line[1:], []
            else: s.append(line)
    if h: out.append((h, "".join(s)))
    return out

def clean(seq):
    seq = seq.upper().replace("*", "")
    return "".join(c for c in seq if c in AA)

def extract_hmms():
    sub = os.path.join(INT, "receptor_subset.hmm")
    if os.path.exists(sub): return sub
    keep, buf, acc = [], [], None
    with gzip.open(os.path.join(RAW, "pfam", "Pfam-A.hmm.gz"), "rt") as f:
        for line in f:
            buf.append(line)
            if line.startswith("ACC"): acc = line.split()[1].split(".")[0]
            if line.startswith("//"):
                if acc in HMMS: keep.append("".join(buf))
                buf, acc = [], None
    open(sub, "w").write("".join(keep)); subprocess.run(["hmmpress", "-f", sub], check=True, capture_output=True)
    assert len(keep) == len(HMMS), f"found {len(keep)} of {len(HMMS)} HMMs"
    return sub

def hmmsearch(fasta, tag):
    out = os.path.join(INT, f"{tag}.domtbl")
    if not os.path.exists(out):
        subprocess.run(["hmmsearch", "--cut_ga", "--cpu", "4", "--noali", "-o", "/dev/null", "--domtblout", out, extract_hmms(), fasta], check=True)
    hits = {}
    for line in open(out):
        if line.startswith("#"): continue
        p = line.split(); hits.setdefault(p[0], set()).add(p[4].split(".")[0])
    return hits

def tmhmm_like(seq):
    """Hydrophobic transmembrane-segment heuristic (Kyte-Doolittle window 19, mean >= 1.6) outside the first 40 aa (signal peptide)."""
    kd = dict(A=1.8,R=-4.5,N=-3.5,D=-3.5,C=2.5,Q=-3.5,E=-3.5,G=-0.4,H=-3.2,I=4.5,L=3.8,K=-3.9,M=1.9,F=2.8,P=-1.6,S=-0.8,T=-0.7,W=-0.9,Y=-1.3,V=4.2)
    v = np.array([kd.get(c, 0) for c in seq]);
    if len(v) < 60: return False
    w = np.convolve(v, np.ones(19) / 19, mode="valid")
    return bool((w[40:] >= 1.6).any())

def architecture(doms, seq):
    d = doms or set()
    has = lambda *ids: any(i in d for i in ids)
    nb, kin = has("PF00931"), has("PF00069", "PF07714")
    lrr = has("PF00560", "PF12799", "PF13855", "PF08263", "PF13516")
    lys, lec = has("PF01476"), has("PF01453", "PF00139", "PF00954", "PF08276")
    wak, mal, crk = has("PF13947", "PF14380", "PF07645"), has("PF11721", "PF12819"), has("PF01657")
    tm = tmhmm_like(seq)
    if nb: return "NLR"
    if kin and tm and lrr: return "LRR-RLK"
    if kin and tm and lys: return "LysM-RLK"
    if kin and tm and lec: return "Lectin-RLK"
    if kin and tm and (wak or mal or crk): return "other-ectodomain-RLK"
    if (not kin) and tm and lrr: return "LRR-RLP"
    if (not kin) and lys: return "LysM-RLP"
    if has("PF01582", "PF13676"): return "TIR-only"
    return "none"

def build():
    # ---- Swiss-Prot plants
    sp = pd.read_csv(os.path.join(RAW, "uniprot", "sprot_viridiplantae.tsv.gz"), sep="\t").fillna("")
    sp["seq"] = sp.Sequence.map(clean)
    q = lambda f: set(pd.read_csv(os.path.join(RAW, "uniprot", f), sep="\t")["GENE PRODUCT ID"])
    imm_exp, dev_exp = q("quickgo_GO_0098542_exp.tsv"), q("quickgo_GO_0032502_exp.tsv")
    gop = sp["Gene Ontology (biological process)"]
    any_def = gop.str.contains(r"defense|immun|resistance to|response to (?:bacteri|fung|virus|oomycete|insect|nematode)", case=False) | sp.Keywords.str.contains("Plant defense")
    fam = sp["Taxonomic lineage"].map(lambda s: (re.findall(r"([A-Za-z]+) \(family\)", s) or [""])[0])
    # ---- RefPlantNLR
    rp = read_fasta(os.path.join(RAW, "refplantnlr", "RefPlantNLR_AA.fasta"))
    meta = pd.read_excel(os.path.join(RAW, "refplantnlr", "Table_S1.xlsx"))
    rp_df = pd.DataFrame({"id": ["RefPlantNLR|" + h.split()[0] for h, _ in rp], "seq": [clean(s) for _, s in rp]})
    rp_df["rp_id"] = [h.split()[0] for h, _ in rp]
    rp_df = rp_df.merge(meta[["ID", "Order", "Host", "Subclass"]], left_on="rp_id", right_on="ID", how="left")
    # ---- all sequences for domain annotation
    allfa = os.path.join(INT, "all_labelled_candidates.fasta")
    with open(allfa, "w") as f:
        for a, s in zip(sp.Entry, sp.seq): f.write(f">{a}\n{s}\n")
        for a, s in zip(rp_df.id, rp_df.seq): f.write(f">{a}\n{s}\n")
    hits = hmmsearch(allfa, "labelled")
    sp["domains"] = sp.Entry.map(lambda a: ";".join(sorted(hits.get(a, []))))
    sp["arch"] = [architecture(hits.get(a), s) for a, s in zip(sp.Entry, sp.seq)]
    rp_df["domains"] = rp_df.id.map(lambda a: ";".join(sorted(hits.get(a, []))))
    rp_df["arch"] = [architecture(hits.get(a), s) for a, s in zip(rp_df.id, rp_df.seq)]
    rows = []
    for i, r in sp.iterrows():
        receptor = r.arch not in ("none",)
        if r.Entry in imm_exp and receptor: lab = "P_imm_exp"
        elif receptor and (r.Entry in dev_exp) and not any_def[i]: lab = "N_dev"
        elif (not receptor) and not any_def[i]: lab = "N_gen_pool"
        elif receptor: lab = "U_receptor_unlabelled"
        else: lab = "U_defense_nonreceptor"
        rows.append(dict(id=r.Entry, source="SwissProt_2026_04", organism=r["Organism"], taxon_id=r["Organism (ID)"], family=fam[i],
                         length=len(r.seq), arch=r.arch, domains=r.domains, label=lab, created=r["Date of creation"], seq=r.seq))
    for _, r in rp_df.iterrows():
        rows.append(dict(id=r.id, source="RefPlantNLR_v20200528", organism=r.Host, taxon_id="", family="", order=r.Order,
                         length=len(r.seq), arch=r.arch, domains=r.domains, label="P_refplantnlr", created="", seq=r.seq))
    df = pd.DataFrame(rows)
    # generic negatives: fixed random sample of 10,000 from the pool (pre-registered size and seed)
    pool = df.index[df.label == "N_gen_pool"]
    rng = np.random.default_rng(SEED); pick = rng.choice(pool, size=min(10000, len(pool)), replace=False)
    df.loc[pick, "label"] = "N_gen"
    df = df[df.label.isin(["P_imm_exp", "P_refplantnlr", "N_dev", "N_gen", "U_receptor_unlabelled"])].copy()
    # exact-duplicate sequences across sources: keep first (Swiss-Prot), record duplicates
    df["seq_sha1"] = df.seq.map(lambda s: hashlib.sha1(s.encode()).hexdigest())
    dup = df.duplicated("seq_sha1", keep="first"); df["exact_dup_of_other"] = dup
    return df

def cluster(df, ids=(0.3, 0.4, 0.6, 0.9)):
    fa = os.path.join(INT, "bench.fasta")
    with open(fa, "w") as f:
        for a, s in zip(df.id, df.seq): f.write(f">{a}\n{s}\n")
    for t in ids:
        pre = os.path.join(INT, f"clu{int(t*100)}")
        if not os.path.exists(pre + "_cluster.tsv"):
            subprocess.run(["mmseqs", "easy-cluster", fa, pre, os.path.join(INT, "tmp"), "--min-seq-id", str(t), "-c", "0.5", "--cov-mode", "0",
                            "-s", "7.5", "--cluster-mode", "0", "--threads", "4", "-v", "1"], check=True)
        m = pd.read_csv(pre + "_cluster.tsv", sep="\t", header=None, names=["rep", "mem"]).set_index("mem").rep
        df[f"clu{int(t*100)}"] = df.id.map(m)
    return df

if __name__ == "__main__":
    df = build(); df = cluster(df)
    cols = [c for c in df.columns if c != "seq"]
    df[cols].to_csv(os.path.join(PROC, "rprot_proteins.tsv"), sep="\t", index=False)
    with open(os.path.join(PROC, "rprot_seqs.fasta"), "w") as f:
        for a, s in zip(df.id, df.seq): f.write(f">{a}\n{s}\n")
    summ = {"label_counts": df.label.value_counts().to_dict(), "arch_by_label": pd.crosstab(df.arch, df.label).to_dict(),
            "clusters": {c: int(df[c].nunique()) for c in df.columns if c.startswith("clu")}}
    json.dump(summ, open(os.path.join(PROC, "rprot_summary.json"), "w"), indent=1); print(json.dumps(summ, indent=1))
