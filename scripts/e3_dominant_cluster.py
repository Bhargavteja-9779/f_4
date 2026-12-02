#!/usr/bin/env python3
"""V3-5: identify the members of the dominant 30%-identity cluster in the E3 LRR subset (the cluster whose removal
changes the E3 estimate). Writes results/audit/e3_dominant_cluster.json and supplementary/tableS6_e3_dominant_cluster.csv.
Gene symbols come from the committed Arabidopsis proteome table (data/processed/arabidopsis_longest_isoform.tsv); other
species are listed by UniProt accession only."""
import sys, json, pandas as pd
sys.path.insert(0, "src")
from rprot import e3v2
s = e3v2.subset()
top = s.clu30.value_counts().index[0]; m = s[s.clu30 == top].copy()
sym = pd.read_csv("data/processed/arabidopsis_longest_isoform.tsv", sep="\t", usecols=["acc", "gene"]).set_index("acc").gene
m["gene_symbol"] = m.id.map(sym).fillna("")
m["species"] = m.organism.str.split(" \\(").str[0]
m["role"] = m.y.map({1: "immune", 0: "developmental"})
tab = m[["id", "gene_symbol", "species", "arch", "role", "length", "clu40", "clu60"]].sort_values(["role", "arch", "id"])
tab.to_csv("supplementary/tableS6_e3_dominant_cluster.csv", index=False)
out = dict(cluster_rep=str(top), n=int(len(m)), immune=int(m.y.sum()), developmental=int((1 - m.y).sum()),
           by_arch=m.groupby(["arch", "role"]).size().unstack(fill_value=0).to_dict(orient="index"),
           species=m.species.value_counts().to_dict(), n_species=int(m.species.nunique()),
           n_clusters_40=int(m.clu40.nunique()), n_clusters_60=int(m.clu60.nunique()),
           n_rest=int(len(s) - len(m)), n_rest_clusters=int(s[s.clu30 != top].clu30.nunique()))
json.dump(out, open("results/audit/e3_dominant_cluster.json", "w"), indent=1); print(json.dumps(out))
