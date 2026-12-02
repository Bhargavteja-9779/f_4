"""Cluster-bootstrap CIs and paired comparisons (PREREGISTRATION: unit = clu30 cluster; 2,000 resamples)."""
import numpy as np
from sklearn.metrics import roc_auc_score
from statsmodels.stats.proportion import proportion_confint

def wilson(k, n): lo, hi = proportion_confint(k, n, method="wilson"); return float(lo), float(hi)

def _resample_idx(clusters, rng):
    u, inv = np.unique(clusters, return_inverse=True)
    members = [np.where(inv == i)[0] for i in range(len(u))]
    pick = rng.integers(0, len(u), len(u)); return np.concatenate([members[i] for i in pick])

def cluster_boot_auc(y, scores, clusters, B=2000, seed=0):
    """scores: dict name -> array. Returns point AUCs, CIs, and pairwise delta distributions."""
    rng = np.random.default_rng(seed); names = list(scores)
    pt = {n: float(roc_auc_score(y, scores[n])) for n in names}
    boot = {n: [] for n in names}
    for _ in range(B):
        ix = _resample_idx(clusters, rng)
        if y[ix].min() == y[ix].max(): continue
        for n in names: boot[n].append(roc_auc_score(y[ix], scores[n][ix]))
    boot = {n: np.array(v) for n, v in boot.items()}
    ci = {n: (float(np.percentile(boot[n], 2.5)), float(np.percentile(boot[n], 97.5))) for n in names}
    return pt, ci, boot

def paired_delta(boot, a, b, pt):
    d = boot[a] - boot[b]; d = d[~np.isnan(d)]; p = 2 * (1 + min(int((d <= 0).sum()), int((d >= 0).sum()))) / (len(d) + 1)   # never 0 (R03-13)
    return dict(delta=pt[a] - pt[b], lo=float(np.percentile(d, 2.5)), hi=float(np.percentile(d, 97.5)), p=float(min(1.0, p)))

def holm(pvals):
    """pvals: dict -> adjusted dict (Holm 1979)."""
    items = sorted(pvals.items(), key=lambda t: t[1]); m = len(items); out, run = {}, 0.0
    for i, (k, p) in enumerate(items):
        run = max(run, min(1.0, (m - i) * p)); out[k] = run
    return out
