#!/usr/bin/env python3
"""Error analysis (R00-13, R00-4, R01-6) -> results/audit/error_analysis.json
(a) External PRGdb 5.0 reference R genes (<40% and <90% identity to the benchmark): receptor architecture (same Pfam subset and
    hydropathy rule as for unlabelled proteins) of PRGminer hits and misses.
(b) Arabidopsis proteome (E4): PRGminer calls on proteins with neither receptor nor kinase architecture, grouped by keyword in the
    UniProt protein name (first matching category in the order listed)."""
import os, sys, gzip, json, re, pandas as pd
sys.path.insert(0, "src")
from rprot import build_sets, sets
E = pd.read_csv("results/release_v2/external_prgminer.csv.gz", dtype={"id": str})
seqs = {}; cur = None; names = {}
for l in gzip.open("data/raw/prgdb/PRGdb5_ReferenceResistanceGenes.fasta.gz", "rt"):
    if l.startswith(">"):
        cur = l[1:].split()[0]; seqs[cur] = ""; m = re.search(r'gene_name="([^"]*)"', l); names[cur] = m.group(1) if m else ""
    else: seqs[cur] += l.strip()
E = E[E.id.isin(seqs)].copy(); fa = os.path.join(sets.INT, "external_prgdb5.fasta")
with open(fa, "w") as f: [f.write(f">{i}\n{build_sets.clean(seqs[i])}\n") for i in E.id]
hits = build_sets.hmmsearch(fa, "external_prgdb5")
E["arch2"] = [build_sets.architecture(hits.get(i), build_sets.clean(seqs[i])) for i in E.id]; E["gene"] = E.id.map(names)
out = {}
for k, m in (("keep40", E.keep), ("keep90", E.keep90)):
    s = E[m.astype(bool)]
    out[k] = dict(n=int(len(s)), by_arch={a: dict(n=int((s.arch2 == a).sum()), called=int(s[s.arch2 == a].prg_call_R.sum())) for a in sorted(s.arch2.unique())},
                  missed=[dict(gene=g, arch=a) for g, a in zip(s[~s.prg_call_R.astype(bool)].gene, s[~s.prg_call_R.astype(bool)].arch2)])
A = pd.read_csv("results/runs_v2/E4/arabidopsis_v2.csv.gz"); hdr = {}
for l in gzip.open("data/raw/uniprot/arabidopsis_UP000006548.fasta.gz", "rt"):
    if l.startswith(">"): acc = l.split("|")[1]; hdr[acc] = re.sub(r" OS=.*", "", l.split(" ", 1)[1]).strip()
c = A[(A.arch == "none") & A.prg_call_R.astype(bool)].copy(); c["name"] = c.acc.map(hdr).fillna("")
CATS = [("kinase (no receptor ectodomain detected)", r"kinase"), ("disease resistance / defence-annotated", r"disease resistance|resistance protein|defen[cs]e|pathogenesis"),
        ("leucine-rich repeat (other)", r"leucine-rich|LRR"), ("uncharacterised / putative", r"uncharacteri[sz]ed|unknown|putative|probable"),
        ("transporter / channel", r"transporter|channel|ATPase"), ("transcription factor", r"transcription factor|zinc finger"), ("F-box / ubiquitin", r"F-box|ubiquitin|E3")]
def cat(n):
    for lab, rx in CATS:
        if re.search(rx, n, re.I): return lab
    return "other named proteins"
c["cat"] = c.name.map(cat)
out["arabidopsis_none_calls"] = dict(n=int(len(c)), by_category={k: int(v) for k, v in c.cat.value_counts().items()},
                                     median_length=float(c.length.median()), median_length_all_none=float(A[A.arch == "none"].length.median()))
os.makedirs("results/audit", exist_ok=True); json.dump(out, open("results/audit/error_analysis.json", "w"), indent=1); print(json.dumps(out, indent=1)[:3000])
