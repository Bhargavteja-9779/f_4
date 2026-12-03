#!/usr/bin/env python3
"""Download every input of the R-protein study into data/raw/ and verify SHA-256 (data/checksums_rprot.sha256).
Moving sources (UniProt REST, QuickGO) are versioned by the release header and archived as derived files in
data/processed/ (rprot_proteins.tsv, rprot_seqs.fasta), which are the frozen benchmark actually used.
Usage: python scripts/get_data_rprot.py [--write-checksums]"""
import os, sys, hashlib, subprocess, urllib.request, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RAW = os.path.join(ROOT, "data", "raw")
UP = "https://rest.uniprot.org/uniprotkb/stream?compressed=true"
QG = ("https://www.ebi.ac.uk/QuickGO/services/annotation/downloadSearch?goId={}&goUsage=descendants&taxonId=33090&taxonUsage=descendants"
      "&evidenceCode=ECO:0000269&evidenceCodeUsage=descendants&geneProductType=protein"
      "&selectedFields=geneProductId,symbol,qualifier,goId,goName,evidenceCode,goEvidence,reference,taxonId,assignedBy,date")
FILES = {
 "uniprot/sprot_viridiplantae.tsv.gz": (UP + "&format=tsv&query=(reviewed:true)%20AND%20(taxonomy_id:33090)&fields=accession,id,protein_name,gene_names,organism_name,organism_id,lineage,length,sequence,xref_pfam,go_p,go_f,keyword,date_created,date_sequence_modified,protein_existence,annotation_score", {}),
 "uniprot/arabidopsis_UP000006548.fasta.gz": (UP + "&format=fasta&query=(proteome:UP000006548)", {}),
 "uniprot/quickgo_GO_0098542_exp.tsv": (QG.format("GO:0098542"), {"Accept": "text/tsv"}),
 "uniprot/quickgo_GO_0006952_exp.tsv": (QG.format("GO:0006952"), {"Accept": "text/tsv"}),
 "uniprot/quickgo_GO_0032502_exp.tsv": (QG.format("GO:0032502"), {"Accept": "text/tsv"}),
 "refplantnlr/RefPlantNLR_AA.fasta": ("https://zenodo.org/records/3936022/files/Supplemental_dataset_1_RefPlantNLR_v.20200528_415_AA.fasta?download=1", {}),
 "refplantnlr/Table_S1.xlsx": ("https://zenodo.org/records/3936022/files/Table_S1_RefPlantNLR_v.20200528_415_Description.xlsx?download=1", {}),
 "prgdb/ReferenceResistanceGenes.fasta.gz": ("https://prgdb.org/prgdb4/ReferenceResistanceGenes.fasta.gz", {}),
 "prgdb/PRGdb5_ReferenceResistanceGenes.fasta.gz": ("https://prgdb.org/prgdb5/ReferenceResistanceGenes.fasta.gz", {}),
 "pfam/Pfam-A.hmm.gz": ("https://ftp.ebi.ac.uk/pub/databases/Pfam/releases/Pfam39.0/Pfam-A.hmm.gz", {}),
}
VERSIONED = {"pfam/Pfam-A.hmm.gz", "refplantnlr/RefPlantNLR_AA.fasta", "refplantnlr/Table_S1.xlsx", "prgdb/ReferenceResistanceGenes.fasta.gz", "prgdb/PRGdb5_ReferenceResistanceGenes.fasta.gz"}
PRGMINER = ("https://github.com/usubioinfo/PRGminer", "15322bf61fc08bc8efcc534a60fc4f134f00981b")
def sha(p):
    h = hashlib.sha256(); f = open(p, "rb")
    for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def main():
    ck = os.path.join(ROOT, "data", "checksums_rprot.sha256")
    known = dict(l.split()[::-1] for l in open(ck)) if os.path.exists(ck) else {}
    out, bad, missing = {}, [], []
    for rel, (url, hdr) in FILES.items():
        p = os.path.join(RAW, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
        if not os.path.exists(p):
            for k in range(6):   # streamed in 1-MB blocks with HTTP Range resume of a partial .part file (R08-1: Pfam-A is ~660 MB)
                try:
                    have = os.path.getsize(p + ".part") if os.path.exists(p + ".part") else 0
                    h2 = {**hdr, **({"Range": f"bytes={have}-"} if have else {})}
                    with urllib.request.urlopen(urllib.request.Request(url, headers=h2), timeout=900) as r:
                        mode = "ab" if have and r.status == 206 else "wb"
                        with open(p + ".part", mode) as f:
                            for b in iter(lambda: r.read(1 << 20), b""): f.write(b)
                    os.replace(p + ".part", p); break
                except Exception as e: print("retry", rel, e); time.sleep(5 * 2 ** k)
            else: missing.append(rel); print(f"HUMAN BLOCKER: cannot download {rel}; upload to data/raw/{rel}"); continue
        h = sha(p); out[rel] = h
        status = "OK" if known.get(rel) == h else ("NEW" if rel not in known else ("CHANGED(moving source)" if rel not in VERSIONED else "MISMATCH"))
        if status == "MISMATCH": bad.append(rel)
        print(f"{rel:45s} {os.path.getsize(p)/1e6:8.1f} MB {status}")
    ext = os.path.join(ROOT, "external", "PRGminer")
    if not os.path.exists(ext):
        subprocess.run(["git", "clone", "-q", PRGMINER[0], ext], check=True, env={**os.environ, "GIT_LFS_SKIP_SMUDGE": "1"})
    subprocess.run(["git", "-C", ext, "checkout", "-q", PRGMINER[1]], check=True)
    if "--write-checksums" in sys.argv:
        known.update(out); open(ck, "w").write("".join(f"{known[k]}  {k}\n" for k in sorted(known)))
    if bad: raise SystemExit(f"CHECKSUM MISMATCH {bad}")
    if missing: raise SystemExit(f"HUMAN BLOCKER: not downloaded {missing} (PRGminer was still cloned); upload them to data/raw/")
if __name__ == "__main__": main()
