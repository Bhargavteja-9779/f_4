"""E5 causal domain-ablation audit (PREREGISTRATION amendment A9).

Tests whether the released PRGminer "R" call is causally driven by the defining
receptor domain (NB-ARC for NLRs; protein-kinase for RLKs) rather than the rest
of the sequence. Interventions on copies of benchmark positives already called
R by intact PRGminer: delete the defining domain, shuffle residues within it
(length/composition preserved), and - as a specificity control - delete a
length-matched random non-domain block. Flip rate = fraction of intact-R calls
that become non-R. No held-out test-set access is consumed (these are the
benchmark positives, re-scored under perturbation).
"""
import os, json, subprocess, numpy as np, pandas as pd
from rprot import sets, build_sets, prgminer_eval
from rprot.access_log import log_access

OUT = os.path.join(sets.ROOT, "results")
INT = build_sets.INT
NBARC = {"PF00931"}
KINASE = {"PF00069", "PF07714"}
RLK_ARCH = {"LRR-RLK", "LysM-RLK", "Lectin-RLK", "other-ectodomain-RLK"}
NSEED = 10


def _domtbl_spans(fasta, tag, accs):
    """Return {target_id: [(ali_from0, ali_to0_exclusive), ...]} for the given Pfam accessions."""
    out = os.path.join(INT, f"{tag}.domtbl")
    if os.path.exists(out):
        os.remove(out)
    subprocess.run(["hmmsearch", "--cut_ga", "--cpu", "4", "--noali", "-o", "/dev/null",
                    "--domtblout", out, build_sets.extract_hmms(), fasta], check=True)
    spans = {}
    for line in open(out):
        if line.startswith("#"):
            continue
        p = line.split()
        acc = p[4].split(".")[0]
        if acc not in accs:
            continue
        af, at = int(p[17]), int(p[18])  # 1-based inclusive ali coords
        spans.setdefault(p[0], []).append((af - 1, at))  # 0-based, end-exclusive
    return spans


def _merge(spans):
    if not spans:
        return []
    s = sorted(spans)
    out = [list(s[0])]
    for a, b in s[1:]:
        if a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [(a, b) for a, b in out]


def _delete(seq, regions):
    mask = np.ones(len(seq), bool)
    for a, b in regions:
        mask[a:b] = False
    return "".join(c for c, m in zip(seq, mask) if m)


def _shuffle_within(seq, regions, rng):
    s = list(seq)
    idx = [i for a, b in regions for i in range(a, b)]
    res = [s[i] for i in idx]
    rng.shuffle(res)
    for i, c in zip(idx, res):
        s[i] = c
    return "".join(s)


def _random_block_delete(seq, dom_regions, L, rng):
    """Delete one contiguous block of length L entirely outside dom_regions. None if impossible."""
    inside = np.zeros(len(seq), bool)
    for a, b in dom_regions:
        inside[a:b] = True
    valid = [s for s in range(0, len(seq) - L + 1) if not inside[s:s + L].any()]
    if not valid:
        return None
    s = int(rng.choice(valid))
    return seq[:s] + seq[s + L:]


def _mcnemar_exact(n_flip, n_total):
    """One-sided exact binomial that flips exceed 0 among discordant pairs; here all discordant pairs are flips (intact R, ablated nonR), so p = 0.5**n_flip under H0 of no effect vs the discordant count. We instead compare two arms below."""
    return None


def run(reason="E5 domain-ablation audit on benchmark positives (prereg A9)"):
    log_access("E5 ABLATION: perturbed copies of benchmark positives re-scored with released PRGminer (no external/held-out access)", reason)
    d = sets.load_benchmark()
    P = d[d.grp == "P"].reset_index(drop=True)

    # write all P to fasta; get domain spans
    fa = os.path.join(INT, "e5_P.fasta")
    with open(fa, "w") as f:
        for _, r in P.iterrows():
            f.write(f">{r.id}\n{r.seq}\n")
    nb_spans = _domtbl_spans(fa, "e5_P", NBARC)
    kin_spans = _domtbl_spans(fa, "e5_P", KINASE)

    # intact PRGminer calls
    p_int, _, _ = prgminer_eval.score(P.seq.tolist())
    P["intact_R"] = p_int >= 0.5

    groups = {
        "NLR": (P.arch == "NLR", nb_spans, "NB-ARC"),
        "RLK": (P.arch.isin(RLK_ARCH), kin_spans, "protein-kinase"),
    }
    res = {"meta": {"n_P": len(P), "nseed": NSEED, "defining": {"NLR": "PF00931", "RLK": "PF00069/PF07714"}}, "groups": {}}

    for gname, (gmask, spanmap, domlabel) in groups.items():
        sub = P[gmask].reset_index(drop=True)
        # keep proteins with a detected defining domain AND called R intact
        rows = []
        for _, r in sub.iterrows():
            regs = _merge(spanmap.get(r.id, []))
            if regs and r.intact_R:
                rows.append((r.id, r.seq, regs))
        n_eligible = len(rows)
        if n_eligible == 0:
            res["groups"][gname] = {"domain": domlabel, "n_eligible": 0}
            continue

        # delete_domain (deterministic)
        del_seqs = [_delete(seq, regs) for _, seq, regs in rows]
        p_del, _, _ = prgminer_eval.score(del_seqs)
        flip_del = (p_del < 0.5)  # intact R -> nonR
        domlen = [sum(b - a for a, b in regs) for _, _, regs in rows]

        # shuffle_domain + control_delete_random, seeds 0..NSEED-1
        shuf_flip_per_seed, ctrl_flip_per_seed = [], []
        ctrl_eligible_mask = None
        for sd in range(NSEED):
            rng = np.random.default_rng(sd)
            shuf_seqs = [_shuffle_within(seq, regs, rng) for _, seq, regs in rows]
            ps, _, _ = prgminer_eval.score(shuf_seqs)
            shuf_flip_per_seed.append(float((ps < 0.5).mean()))
            # control: length-matched random non-domain block delete
            ctrl_seqs, ctrl_ok = [], []
            for (cid, seq, regs), L in zip(rows, domlen):
                cs = _random_block_delete(seq, regs, L, rng)
                ctrl_ok.append(cs is not None)
                ctrl_seqs.append(cs if cs is not None else seq)
            pc, _, _ = prgminer_eval.score(ctrl_seqs)
            ok = np.array(ctrl_ok)
            flip_c = (pc < 0.5) & ok
            ctrl_flip_per_seed.append(float(flip_c.sum() / ok.sum()) if ok.sum() else float("nan"))
            if ctrl_eligible_mask is None:
                ctrl_eligible_mask = ok
        # seed-0 paired McNemar: delete_domain vs control_delete_random (both deletions, length-matched)
        rng0 = np.random.default_rng(0)
        ctrl0_seqs, ctrl0_ok = [], []
        for (cid, seq, regs), L in zip(rows, domlen):
            cs = _random_block_delete(seq, regs, L, rng0)
            ctrl0_ok.append(cs is not None)
            ctrl0_seqs.append(cs if cs is not None else seq)
        pc0, _, _ = prgminer_eval.score(ctrl0_seqs)
        ok0 = np.array(ctrl0_ok)
        fd = flip_del & ok0            # domain-delete flipped (among control-eligible)
        fc = (pc0 < 0.5) & ok0         # control-delete flipped
        b = int((fd & ~fc).sum())      # domain flipped, control did not
        c = int((~fd & fc).sum())      # control flipped, domain did not
        from scipy.stats import binomtest
        mcn_p = binomtest(b, b + c, 0.5, alternative="greater").pvalue if (b + c) > 0 else float("nan")

        res["groups"][gname] = {
            "domain": domlabel,
            "n_eligible": n_eligible,
            "n_control_eligible": int(ok0.sum()),
            "flip_delete_domain": float(flip_del.mean()),
            "flip_delete_domain_control_eligible": float((flip_del & ok0).sum() / ok0.sum()) if ok0.sum() else None,
            "flip_shuffle_domain_mean": float(np.mean(shuf_flip_per_seed)),
            "flip_shuffle_domain_sd": float(np.std(shuf_flip_per_seed)),
            "flip_shuffle_domain_per_seed": shuf_flip_per_seed,
            "flip_control_delete_random_mean": float(np.nanmean(ctrl_flip_per_seed)),
            "flip_control_delete_random_sd": float(np.nanstd(ctrl_flip_per_seed)),
            "flip_control_delete_random_per_seed": ctrl_flip_per_seed,
            "mcnemar_seed0_domain_gt_control": {"b_domain_only": b, "c_control_only": c, "p_one_sided": float(mcn_p)},
            "mean_domain_len": float(np.mean(domlen)),
            "mean_protein_len": float(np.mean([len(s) for _, s, _ in rows])),
        }
        print(f"E5 {gname}: eligible={n_eligible} flip_del={flip_del.mean():.3f} "
              f"flip_shuf={np.mean(shuf_flip_per_seed):.3f} flip_ctrl={np.nanmean(ctrl_flip_per_seed):.3f} "
              f"McNemar b={b} c={c} p={mcn_p:.2e}", flush=True)

    json.dump(res, open(os.path.join(OUT, "e5_ablation.json"), "w"), indent=1)
    print("wrote results/e5_ablation.json", flush=True)


LRR = {"PF00560", "PF12799", "PF13855", "PF08263", "PF13516"}
LRR_RLK = {"LRR-RLK", "LRR-RLP"}


def _eval_target(rows, nseed=NSEED):
    """rows: list of (id, seq, [(a,b),...] regions). Returns flip-rate metrics + seed-0 McNemar vs length-matched control."""
    from scipy.stats import binomtest
    del_seqs = [_delete(seq, regs) for _, seq, regs in rows]
    p_del, _, _ = prgminer_eval.score(del_seqs)
    flip_del = (p_del < 0.5)
    reglen = [sum(b - a for a, b in regs) for _, _, regs in rows]
    shuf_flip, ctrl_flip = [], []
    for sd in range(nseed):
        rng = np.random.default_rng(sd)
        ps, _, _ = prgminer_eval.score([_shuffle_within(seq, regs, rng) for _, seq, regs in rows])
        shuf_flip.append(float((ps < 0.5).mean()))
        cs, ok = [], []
        for (cid, seq, regs), L in zip(rows, reglen):
            c = _random_block_delete(seq, regs, L, rng); ok.append(c is not None); cs.append(c if c is not None else seq)
        pc, _, _ = prgminer_eval.score(cs); ok = np.array(ok)
        ctrl_flip.append(float(((pc < 0.5) & ok).sum() / ok.sum()) if ok.sum() else float("nan"))
    rng0 = np.random.default_rng(0); cs0, ok0 = [], []
    for (cid, seq, regs), L in zip(rows, reglen):
        c = _random_block_delete(seq, regs, L, rng0); ok0.append(c is not None); cs0.append(c if c is not None else seq)
    pc0, _, _ = prgminer_eval.score(cs0); ok0 = np.array(ok0)
    fd = flip_del & ok0; fc = (pc0 < 0.5) & ok0
    b = int((fd & ~fc).sum()); c = int((~fd & fc).sum())
    p = binomtest(b, b + c, 0.5, alternative="greater").pvalue if (b + c) > 0 else float("nan")
    return {"n_eligible": len(rows), "n_control_eligible": int(ok0.sum()),
            "flip_delete": float(flip_del.mean()),
            "flip_shuffle_mean": float(np.mean(shuf_flip)), "flip_shuffle_sd": float(np.std(shuf_flip)),
            "flip_shuffle_per_seed": shuf_flip,
            "flip_control_mean": float(np.nanmean(ctrl_flip)), "flip_control_sd": float(np.nanstd(ctrl_flip)),
            "flip_control_per_seed": ctrl_flip,
            "mcnemar_seed0": {"b_region_only": b, "c_control_only": c, "p_one_sided": float(p)},
            "mean_region_len": float(np.mean(reglen)), "mean_protein_len": float(np.mean([len(s) for _, s, _ in rows]))}


def run_lrr(reason="E5 LRR/ectodomain ablation (prereg A10)"):
    log_access("E5 A10: LRR / ectodomain ablation on benchmark positives (no held-out/external access)", reason)
    d = sets.load_benchmark(); P = d[d.grp == "P"].reset_index(drop=True)
    fa = os.path.join(INT, "e5_P.fasta")
    with open(fa, "w") as f:
        for _, r in P.iterrows():
            f.write(f">{r.id}\n{r.seq}\n")
    nb = _domtbl_spans(fa, "e5_P", NBARC); lrr = _domtbl_spans(fa, "e5_P", LRR)
    p_int, _, _ = prgminer_eval.score(P.seq.tolist()); P["intact_R"] = p_int >= 0.5
    nlr = P[(P.arch == "NLR") & P.intact_R]
    rlk = P[P.arch.isin(LRR_RLK) & P.intact_R]

    def nlr_pfam_lrr():
        return [(r.id, r.seq, _merge(lrr.get(r.id, []))) for _, r in nlr.iterrows() if _merge(lrr.get(r.id, []))]

    def nlr_post_nbarc(minlen=30):
        rows = []
        for _, r in nlr.iterrows():
            nbs = _merge(nb.get(r.id, []))
            if nbs and len(r.seq) - max(b for a, b in nbs) >= minlen:
                rows.append((r.id, r.seq, [(max(b for a, b in nbs), len(r.seq))]))
        return rows

    def nlr_nbarc_plus_post():
        rows = []
        for _, r in nlr.iterrows():
            nbs = _merge(nb.get(r.id, []))
            if nbs:
                rows.append((r.id, r.seq, [(min(a for a, b in nbs), len(r.seq))]))
        return rows

    def rlk_lrr():
        return [(r.id, r.seq, _merge(lrr.get(r.id, []))) for _, r in rlk.iterrows() if _merge(lrr.get(r.id, []))]

    targets = [("NLR_pfam_lrr", nlr_pfam_lrr, "LRR (Pfam-detected)"),
               ("NLR_post_nbarc", nlr_post_nbarc, "post-NB-ARC region (LRR-bearing)"),
               ("NLR_nbarc_plus_post", nlr_nbarc_plus_post, "NB-ARC + post-NB-ARC (joint)"),
               ("RLK_lrr_ecto", rlk_lrr, "LRR ectodomain (Pfam-detected)")]
    out = {}
    for key, builder, dom in targets:
        rows = builder()
        if not rows:
            out[key] = {"domain": dom, "n_eligible": 0}; continue
        m = _eval_target(rows); m["domain"] = dom; out[key] = m
        mc = m["mcnemar_seed0"]
        print(f"E5-A10 {key}: n={m['n_eligible']} del={m['flip_delete']:.3f} shuf={m['flip_shuffle_mean']:.3f} "
              f"ctrl={m['flip_control_mean']:.3f} McNemar b={mc['b_region_only']} c={mc['c_control_only']} p={mc['p_one_sided']:.2e}", flush=True)
    path = os.path.join(OUT, "e5_ablation.json")
    j = json.load(open(path)); j["lrr_groups"] = out; json.dump(j, open(path, "w"), indent=1)
    print("merged lrr_groups into results/e5_ablation.json", flush=True)


if __name__ == "__main__":
    import sys
    arg = " ".join(sys.argv[1:])
    if arg.startswith("lrr"):
        run_lrr()
    else:
        run(arg or "E5 prereg A9")
