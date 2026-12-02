"""E6 (amendment A9; run on branch claude/intelligent-euler-lvfov7 as "E5/A7", renumbered on merge): causal attribution of the released PRGminer "R" call by input perturbation.
Scores the released PRGminer Phase I model (no retraining) on perturbed versions of immune positives
(P_imm_exp, RefPlantNLR) and developmental receptors (N_dev). RQ5: does the call depend on domain
architecture, or only on amino-acid composition? Perturbations (seed 0, pre-registered):
  orig                 - unchanged reference
  dpc_shuffle          - composition-preserving dipeptide shuffle (random Eulerian trail of the residue
                         de Bruijn multigraph); preserves the exact adjacent-dipeptide multiset -> DPC identical
  aa_shuffle           - uniform residue permutation (0th-order: amino-acid composition only)
  del_domain           - delete the receptor-defining Pfam domain envelopes (HMMS families)
  del_control          - delete a same-total-length contiguous non-domain segment
Only development rows and the released model are used (no training, no split, no benchmark label), so this
cannot overfit the benchmark. Output: results/runs_v2/E6/.
"""
import os, json, random
import numpy as np, pandas as pd
from rprot import sets, build_sets

OUT = os.path.join(sets.ROOT, "results", "runs_v2", "E6")
HMMS = set(build_sets.HMMS)  # receptor-relevant Pfam accessions (architecture-defining)
DOMTBL = os.path.join(sets.INT, "labelled.domtbl")


def parse_domtbl(ids):
    """Return {protein_id: [(pfam_acc, env_from, env_to), ...]} using HMMER domtblout env coords (1-indexed)."""
    want = set(ids); out = {}
    for line in open(DOMTBL):
        if line.startswith("#"): continue
        c = line.split()
        if len(c) < 21: continue
        tgt = c[0]
        if tgt not in want: continue
        acc = c[4].split(".")[0]           # Pfam accession, strip version
        ef, et = int(c[19]), int(c[20])     # env from, env to (1-indexed inclusive)
        out.setdefault(tgt, []).append((acc, ef, et))
    return out


def eulerian_dipeptide_shuffle(seq, rng):
    """Random permutation of seq preserving the exact multiset of adjacent dipeptides (DPC-invariant).
    Build the de Bruijn multigraph on residues (node=residue, edge=adjacent pair); a random Eulerian trail
    from the original start node reproduces the same edge multiset, hence identical DPC. Falls back to the
    original sequence if no Eulerian trail is realisable from that start (flagged)."""
    n = len(seq)
    if n < 3: return seq, True
    start = seq[0]
    # adjacency multiset
    from collections import defaultdict, Counter
    adj = defaultdict(list)
    for a, b in zip(seq, seq[1:]):
        adj[a].append(b)
    for a in adj: rng.shuffle(adj[a])
    # Hierholzer-style greedy trail with backtracking-free random walk; verify edge count preserved
    total_edges = n - 1
    # Fleury/greedy can dead-end; use the "random walk + check" approach repeated a few times
    for _ in range(200):
        a = {k: list(v) for k, v in adj.items()}
        for k in a: rng.shuffle(a[k])
        trail = [start]; cur = start; ok = True
        for _ in range(total_edges):
            if not a.get(cur):
                ok = False; break
            nxt = a[cur].pop()
            trail.append(nxt); cur = nxt
        if ok and len(trail) == n:
            return "".join(trail), True
    return seq, False  # could not realise an Eulerian trail; keep original, flag


def delete_regions(seq, regions):
    """Delete 1-indexed inclusive [f,t] regions from seq (merge overlaps)."""
    if not regions: return seq
    iv = sorted((max(1, f), min(len(seq), t)) for f, t in regions)
    merged = [list(iv[0])]
    for f, t in iv[1:]:
        if f <= merged[-1][1] + 1: merged[-1][1] = max(merged[-1][1], t)
        else: merged.append([f, t])
    keep = []; prev = 0
    for f, t in merged:
        keep.append(seq[prev:f - 1]); prev = t
    keep.append(seq[prev:])
    return "".join(keep)


def control_segment(seq, dom_regions, total_len, rng):
    """A contiguous non-domain segment of length total_len from the inter-domain / terminal residues."""
    n = len(seq); covered = np.zeros(n + 1, bool)
    for f, t in dom_regions: covered[max(1, f):min(n, t) + 1] = True
    free = [i for i in range(1, n + 1) if not covered[i]]  # 1-indexed free positions
    if len(free) < total_len or total_len <= 0: return None
    # longest run of consecutive free positions; take a random window of total_len inside the free runs
    runs = []; s = free[0]; p = free[0]
    for x in free[1:]:
        if x == p + 1: p = x
        else: runs.append((s, p)); s = x; p = x
    runs.append((s, p))
    runs = [r for r in runs if r[1] - r[0] + 1 >= total_len]
    if not runs: return None
    r = runs[rng.randrange(len(runs))]
    start = rng.randint(r[0], r[1] - total_len + 1)
    return [(start, start + total_len - 1)]


def run():
    os.makedirs(OUT, exist_ok=True)
    if os.path.exists(os.path.join(OUT, "DONE")):   # resume: scored outputs are committed
        print("E6 already done (results/runs_v2/E6/DONE); skipping"); return
    from rprot.prgminer_eval import score
    b = sets.load_benchmark()
    df = b[b.label.isin(["P_imm_exp", "P_refplantnlr", "N_dev"])].copy().reset_index(drop=True)
    doms = parse_domtbl(df.id.tolist())
    rng = random.Random(0)

    recs = []
    for _, r in df.iterrows():
        seq = r.seq; dom_all = doms.get(r.id, [])
        dom_recep = [(f, t) for acc, f, t in dom_all if acc in HMMS]
        # dpc-preserving shuffle
        sh, euler_ok = eulerian_dipeptide_shuffle(seq, random.Random(0))
        # 0th-order shuffle
        lst = list(seq); random.Random(0).shuffle(lst); aa_sh = "".join(lst)
        # domain deletion + length-matched control
        del_dom = delete_regions(seq, dom_recep) if dom_recep else seq
        del_len = len(seq) - len(del_dom)
        ctrl = control_segment(seq, dom_recep, del_len, random.Random(0)) if del_len > 0 else None
        del_ctrl = delete_regions(seq, ctrl) if ctrl else seq
        recs.append(dict(id=r.id, label=r.label, arch=r.arch, length=len(seq),
                         n_recep_dom=len(dom_recep), del_len=del_len, euler_ok=euler_ok,
                         ctrl_ok=ctrl is not None,
                         seq_orig=seq, seq_dpc=sh, seq_aa=aa_sh, seq_deldom=del_dom, seq_delctrl=del_ctrl))
    P = pd.DataFrame(recs)

    perts = ["orig", "dpc", "aa", "deldom", "delctrl"]
    cols = {"orig": "seq_orig", "dpc": "seq_dpc", "aa": "seq_aa", "deldom": "seq_deldom", "delctrl": "seq_delctrl"}
    for p in perts:
        seqs = P[cols[p]].tolist()
        pr, _, _ = score(seqs)
        P["p_" + p] = pr
    keep = [c for c in P.columns if not c.startswith("seq_")]
    P[keep].to_csv(os.path.join(OUT, "predictions.csv.gz"), index=False)
    json.dump(dict(n=len(P), perturbations=perts, euler_fail=int((~P.euler_ok).sum()),
                   ctrl_fail=int((~P.ctrl_ok).sum())), open(os.path.join(OUT, "meta.json"), "w"), indent=1)
    open(os.path.join(OUT, "DONE"), "w").write("ok\n")
    print("E6 scored", len(P), "proteins x", len(perts), "perturbations; euler_fail", int((~P.euler_ok).sum()))


if __name__ == "__main__":
    run()
