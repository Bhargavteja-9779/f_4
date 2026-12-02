"""Sequence features: AAC, DPC (overlapping dipeptides), CKSAAP (k=0..5), length; ESM2 mean embeddings (cached)."""
import os, hashlib, numpy as np
from rprot import sets
AAS = "ACDEFGHIKLMNPQRSTVWY"; IDX = {a: i for i, a in enumerate(AAS)}
ESM_REVISIONS = {"facebook/esm2_t6_8M_UR50D": "c731040fcd8d73dceaa04b0a8e6329b345b0f5df",   # repo now served as biohub/...
                 "facebook/esm2_t12_35M_UR50D": "6fbf070e65b0b7291e7bbcd451118c216cff79d8",
                 "facebook/esm2_t30_150M_UR50D": "a695f6045e2e32885fa60af20c13cb35398ce30c",   # amendment A10
                 "facebook/esm2_t33_650M_UR50D": "08e4846e537177426273712802403f7ba8261b6c"}
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
CACHE = os.path.join(sets.ROOT, "data", "interim", "features"); os.makedirs(CACHE, exist_ok=True)

def _ints(s): return np.array([IDX[c] for c in s if c in IDX], dtype=np.int64)
def aac(s):
    v = np.bincount(_ints(s), minlength=20).astype(np.float32); return v / max(v.sum(), 1)
def cksaap(s, kmax=5):
    x = _ints(s); out = []
    for k in range(kmax + 1):
        if len(x) > k + 1:
            v = np.bincount(x[:-k - 1] * 20 + x[k + 1:], minlength=400).astype(np.float32); v /= max(v.sum(), 1)
        else: v = np.zeros(400, np.float32)
        out.append(v)
    return np.concatenate(out)
def dpc(s): return cksaap(s, 0)
def table(seqs, kind):
    f = {"aac": aac, "dpc": dpc, "cksaap": cksaap}[kind]
    return np.vstack([f(s) for s in seqs]).astype(np.float32)

def esm_embed(ids, seqs, model_name="facebook/esm2_t6_8M_UR50D", tag="esm8m", batch_tokens=12000, window=1022):
    """Mean-pooled last-layer embeddings; sequences > window residues: mean over non-overlapping windows. Cached per id."""
    import torch
    from transformers import AutoTokenizer, AutoModel
    path = os.path.join(CACHE, f"{tag}.npz")
    cache = dict(np.load(path, allow_pickle=True)) if os.path.exists(path) else {}
    todo = [(i, s) for i, s in zip(ids, seqs) if i not in cache]
    if todo:
        torch.set_num_threads(os.cpu_count()); rev = ESM_REVISIONS.get(model_name); tok = AutoTokenizer.from_pretrained(model_name, revision=rev); m = AutoModel.from_pretrained(model_name, revision=rev).eval()
        chunks = []  # (id, chunk_seq)
        for i, s in todo:
            for st in range(0, len(s), window): chunks.append((i, s[st:st + window]))
        chunks.sort(key=lambda t: len(t[1])); acc = {}
        b = []
        def flush(b):
            enc = tok([c for _, c in b], return_tensors="pt", padding=True)
            with torch.no_grad(): h = m(**enc).last_hidden_state
            mask = enc["attention_mask"].clone(); mask[:, 0] = 0
            L = mask.sum(1) - 1  # exclude eos
            for r, (i, c) in enumerate(b):
                e = h[r, 1:1 + len(c)].mean(0).numpy(); acc.setdefault(i, []).append((e, len(c)))
        for c in chunks:
            if b and (len(b) + 1) * (len(c[1]) + 2) > batch_tokens: flush(b); b = []
            b.append(c)
        if b: flush(b)
        for i, parts in acc.items():
            w = np.array([n for _, n in parts], float); cache[i] = (np.vstack([e for e, _ in parts]) * w[:, None]).sum(0) / w.sum()
        np.savez(path, **cache)
    return np.vstack([cache[i] for i in ids]).astype(np.float32)
