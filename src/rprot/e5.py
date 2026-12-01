"""E5 (PREREGISTRATION amendment A7): consequence of running a released R-protein predictor on crop proteomes.
For each UniProt reference proteome (one protein per gene, release recorded): receptor architecture (Pfam 39.0 subset +
hydropathy TM rule, same for every species), released PRGminer Phase I call (default threshold 0.5), and the nearest
experimentally characterised homolog among the labelled receptors (P_imm_exp, P_refplantnlr, N_dev, D_dual): best BLASTp
hit by bitscore with identity >= T and >= 50% query and subject coverage (T = 40% primary; 30%, 60% sensitivity).
Descriptive; no labelled-benchmark evaluation and no external-set access.
Usage: PYTHONPATH=src python -m rprot.e5 [species ...]"""
import os, sys, json, gzip, subprocess, urllib.request, hashlib, time
import numpy as np, pandas as pd
from rprot import sets, build_sets, prgminer_eval
from statsmodels.stats.proportion import proportion_confint
FTP = "https://ftp.ebi.ac.uk/pub/databases/uniprot/current_release/knowledgebase/reference_proteomes/Eukaryota/{0}/{0}_{1}.fasta.gz"
SPECIES = {"arabidopsis": ("UP000006548", 3702), "rice": ("UP000059680", 39947), "maize": ("UP000007305", 4577),
           "tomato": ("UP000004994", 4081), "potato": ("UP000011115", 4113), "soybean": ("UP000008827", 3847)}
OUT = os.path.join(sets.ROOT, "results", "runs_v2", "E5"); RAWP = os.path.join(sets.RAW, "proteomes")
LAB = ["P_imm_exp", "P_refplantnlr", "N_dev", "D_dual"]; IDS = (30, 40, 60)

def fetch(sp):
    up, tx = SPECIES[sp]; p = os.path.join(RAWP, f"{up}_{tx}.fasta.gz"); os.makedirs(RAWP, exist_ok=True)
    if not os.path.exists(p):
        with urllib.request.urlopen(FTP.format(up, tx), timeout=900) as r, open(p + ".part", "wb") as f: f.write(r.read())
        os.replace(p + ".part", p)
    return p

def labelled_db():
    db = os.path.join(sets.INT, "e5_labelled")
    d = pd.read_csv(os.path.join(sets.PROC, "rprot_proteins.tsv"), sep="\t"); d = d[d.label.isin(LAB)]
    if not os.path.exists(db + ".pin"):
        seqs = sets.read_fasta(os.path.join(sets.PROC, "rprot_seqs.fasta")); fa = db + ".fasta"
        with open(fa, "w") as f: [f.write(f">{i}\n{seqs[i]}\n") for i in d.id]
        subprocess.run(["makeblastdb", "-in", fa, "-dbtype", "prot", "-out", db], check=True, capture_output=True)
    return db, d.set_index("id")

def run(sp):
    od = os.path.join(OUT, sp); os.makedirs(od, exist_ok=True)
    if os.path.exists(os.path.join(od, "DONE")): print("E5 done", sp); return
    p = fetch(sp); recs = build_sets.read_fasta(p)
    df = pd.DataFrame({"acc": [h.split("|")[1] if "|" in h else h.split()[0] for h, _ in recs],
                       "gene": [(h.split(" GN=")[1].split()[0] if " GN=" in h else "") for h, _ in recs],
                       "seq": [build_sets.clean(s) for _, s in recs]})
    df = df[df.seq.str.len() >= 30].reset_index(drop=True)
    fa = os.path.join(sets.INT, f"e5_{sp}.fasta")
    with open(fa, "w") as f: [f.write(f">{a}\n{s}\n") for a, s in zip(df.acc, df.seq)]
    hits = build_sets.hmmsearch(fa, f"e5_{sp}")
    df["arch"] = [build_sets.architecture(hits.get(a), s) for a, s in zip(df.acc, df.seq)]
    t0 = time.time(); pr, c2, _ = prgminer_eval.score(df.seq.tolist()); df["prg_p_R"] = pr; df["prg_call_R"] = pr >= 0.5; df["prg_class2"] = c2
    # nearest characterised homolog (only proteins that PRGminer calls R or that have receptor/kinase architecture are searched)
    q = df[df.prg_call_R | (df.arch != "none")]
    qfa = os.path.join(sets.INT, f"e5_{sp}_q.fasta")
    with open(qfa, "w") as f: [f.write(f">{a}\n{s}\n") for a, s in zip(q.acc, q.seq)]
    db, lab = labelled_db(); bo = os.path.join(sets.INT, f"e5_{sp}.blastp.tsv")
    if not os.path.exists(bo):
        subprocess.run(["blastp", "-query", qfa, "-db", db, "-evalue", "1e-5", "-max_target_seqs", "50", "-num_threads", "4",
                        "-outfmt", "6 qseqid sseqid pident length qlen slen bitscore", "-out", bo + ".part"], check=True)
        os.replace(bo + ".part", bo)
    b = pd.read_csv(bo, sep="\t", header=None, names=["q", "s", "pid", "alen", "qlen", "slen", "bits"])
    b = b[(b.alen / b.qlen >= 0.5) & (b.alen / b.slen >= 0.5)]
    for T in IDS:
        bt = b[b.pid >= T].sort_values("bits", ascending=False).drop_duplicates("q").set_index("q")
        df[f"nn{T}"] = df.acc.map(bt.s); df[f"nn{T}_label"] = df[f"nn{T}"].map(lab.label).fillna("none")
        df[f"nn{T}_pid"] = df.acc.map(bt.pid)
    keep = df[df.prg_call_R | (df.arch != "none")].drop(columns=["seq"])
    keep.to_csv(os.path.join(od, "calls_and_receptors.csv.gz"), index=False)
    S = summarise(df); S.update(species=sp, proteome=SPECIES[sp][0], taxon=SPECIES[sp][1], n_proteins=int(len(df)),
                                fasta_sha256=hashlib.sha256(open(p, "rb").read()).hexdigest(), prgminer_commit=prgminer_eval.PRG_COMMIT,
                                prgminer_seconds=round(time.time() - t0, 1))
    json.dump(S, open(os.path.join(od, "summary.json"), "w"), indent=1); open(os.path.join(od, "DONE"), "w").write("ok\n")
    print("E5", sp, json.dumps({k: v for k, v in S.items() if not isinstance(v, dict)}), flush=True)

def wilson(k, n):
    if n == 0: return [None, None]
    lo, hi = proportion_confint(k, n, method="wilson"); return [float(lo), float(hi)]

def summarise(df):
    c = df[df.prg_call_R]; nlr_rule = df.arch.isin(["NLR"])
    S = dict(n_called=int(len(c)), calls_by_arch=c.arch.value_counts().to_dict(), arch_counts=df.arch.value_counts().to_dict())
    nonNLR_rec = c.arch.isin(["LRR-RLK", "LRR-RLP", "LysM-RLK", "LysM-RLP", "Lectin-RLK", "other-ectodomain-RLK", "cytoplasmic-kinase"])
    S["frac_calls_nonNLR_receptor_or_kinase"] = float(nonNLR_rec.mean()); S["frac_calls_nonNLR_receptor_or_kinase_ci"] = wilson(int(nonNLR_rec.sum()), len(c))
    S["frac_calls_NLR"] = float((c.arch == "NLR").mean()); S["frac_calls_none"] = float((c.arch == "none").mean())
    for T in IDS:
        L = c[f"nn{T}_label"]; h = L != "none"; dev = (L == "N_dev").sum(); imm = L.isin(["P_imm_exp", "P_refplantnlr"]).sum(); dual = (L == "D_dual").sum()
        S[f"id{T}"] = dict(n_with_homolog=int(h.sum()), frac_with_homolog=float(h.mean()), n_dev=int(dev), n_imm=int(imm), n_dual=int(dual),
                           frac_dev_among_homolog=float(dev / h.sum()) if h.sum() else None, frac_dev_ci=wilson(int(dev), int(h.sum())),
                           frac_imm_among_homolog=float(imm / h.sum()) if h.sum() else None,
                           ratio_dev_per_imm=float(dev / imm) if imm else None,
                           nlr_rule_n=int(nlr_rule.sum()), nlr_rule_dev=int((df[nlr_rule][f"nn{T}_label"] == "N_dev").sum()))
    return S

if __name__ == "__main__":
    for sp in (sys.argv[1:] or list(SPECIES)): run(sp)
