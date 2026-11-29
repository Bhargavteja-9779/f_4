import os, sys, numpy as np, pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from rprot import features, stats

def test_dpc_sums_to_one():
    v = features.dpc("ACDEFGHIKLMNPQRSTVWYAC"); assert v.shape == (400,) and abs(v.sum() - 1) < 1e-6

def test_cksaap_shape():
    assert features.cksaap("ACDEFGHIKLMNPQRSTVWY" * 3).shape == (2400,)

def test_holm_monotone():
    h = stats.holm({"a": 0.01, "b": 0.04, "c": 0.03}); assert h["a"] == pytest.approx(0.03) and h["c"] == pytest.approx(0.06) and h["b"] == pytest.approx(0.06)

def test_cluster_boot_perfect():
    y = np.array([0, 0, 1, 1] * 10); s = {"m": y.astype(float)}; cl = np.repeat(np.arange(20), 2)
    pt, ci, _ = stats.cluster_boot_auc(y, s, cl, B=50); assert pt["m"] == 1.0 and ci["m"][0] == 1.0

@pytest.mark.skipif(not os.path.exists(os.path.join(os.path.dirname(__file__), "..", "data", "processed", "rprot_proteins.tsv")), reason="benchmark not built")
def test_folds_cluster_disjoint_and_lock():
    from rprot import sets, e2_cv
    b = sets.load_benchmark(); d = b[~b.locked].reset_index(drop=True)
    assert not set(d.clu30) & set(b[b.locked].clu30)               # locked clusters never in development
    f = e2_cv.folds(d, "cluster30", 0)
    for k in range(5): assert not set(d.clu30[f == k]) & set(d.clu30[f != k])   # cluster-disjoint folds
    assert d.N_gen_len.sum() > 0 and (d.grp[d.N_gen_len] == "N_gen").all()
