#!/usr/bin/env python3
"""Amendment A10 item 3 (R07-5): does the E6 dipeptide-preserving shuffle hold PRGminer's own input constant?
PRGminer's DPC counts NON-overlapping occurrences (str.count, rounded to 2 decimals). For each E6 protein, regenerate the
deterministic shuffle (random.Random(0), as in e6.py) and compare PRGminer's encoding of original and shuffled sequence.
Output results/audit/e6_encoding.json."""
import sys, json, random, numpy as np, pandas as pd
sys.path.insert(0, "src")
from scipy.stats import spearmanr
from rprot import sets, e6
AA = "ACDEFGHIKLMNPQRSTVWY"
def dpc(s):
    n = len(s); return np.array([round(s.count(a + b) / (n - 1) * 100, 2) for a in AA for b in AA])
P = pd.read_csv("results/runs_v2/E6/predictions.csv.gz"); b = sets.load_benchmark().set_index("id")
rows = []
for r in P.itertuples():
    seq = b.loc[r.id, "seq"]; sh, ok = e6.eulerian_dipeptide_shuffle(seq, random.Random(0))
    if not ok: continue
    d = float(np.abs(dpc(seq) - dpc(sh)).sum()); rows.append(dict(id=r.id, l1=d, dP=abs(r.p_dpc - r.p_orig)))
D = pd.DataFrame(rows); rho, p = spearmanr(D.l1, D.dP)
out = dict(n=int(len(D)), frac_identical_encoding=float((D.l1 == 0).mean()), median_l1=float(D.l1.median()), max_l1=float(D.l1.max()),
           spearman_rho=float(rho), spearman_p=float(p), max_dP_identical=float(D[D.l1 == 0].dP.max()) if (D.l1 == 0).any() else None,
           max_dP_changed=float(D[D.l1 > 0].dP.max()) if (D.l1 > 0).any() else None)
json.dump(out, open("results/audit/e6_encoding.json", "w"), indent=1); print(json.dumps(out, indent=1))
