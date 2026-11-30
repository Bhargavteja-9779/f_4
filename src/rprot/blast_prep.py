import os, subprocess
from rprot import sets
def dev_allvsall(evalue=10):
    out = os.path.join(sets.INT, "dev_allvsall.blastp.tsv")
    if os.path.exists(out): return out
    b = sets.load_benchmark(); d = b[~b.locked]
    fa = os.path.join(sets.INT, "dev.fasta")
    with open(fa, "w") as f: [f.write(f">{i}\n{s}\n") for i, s in zip(d.id, d.seq)]
    db = os.path.join(sets.INT, "devdb"); subprocess.run(["makeblastdb", "-in", fa, "-dbtype", "prot", "-out", db], check=True, capture_output=True)
    subprocess.run(["blastp", "-query", fa, "-db", db, "-evalue", str(evalue), "-outfmt", "6", "-max_target_seqs", "500", "-num_threads", "4", "-out", out + ".part"], check=True)
    os.replace(out + ".part", out); return out

def v2_allvsall(evalue=10):
    out = os.path.join(sets.INT, "v2_allvsall.blastp.tsv")
    if os.path.exists(out): return out
    d = sets.load_benchmark(); fa = os.path.join(sets.INT, "v2.fasta")
    with open(fa, "w") as f: [f.write(f">{i}\n{s}\n") for i, s in zip(d.id, d.seq)]
    db = os.path.join(sets.INT, "v2db"); subprocess.run(["makeblastdb", "-in", fa, "-dbtype", "prot", "-out", db], check=True, capture_output=True)
    subprocess.run(["blastp", "-query", fa, "-db", db, "-evalue", str(evalue), "-outfmt", "6", "-max_target_seqs", "500", "-num_threads", "4", "-out", out + ".part"], check=True)
    os.replace(out + ".part", out); return out
