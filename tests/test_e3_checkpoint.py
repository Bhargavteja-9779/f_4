"""E3 checkpoint/resume reproduces an uninterrupted run exactly (fast method, few permutations)."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
def test_resume_identical(tmp_path):
    from rprot import e3v2
    e3v2.CKPT_EVERY = 2; out0 = e3v2.OUT
    try:
        e3v2.OUT = str(tmp_path / "A"); e3v2.run(["length_lr"], n_perm=4)
        e3v2.OUT = str(tmp_path / "B"); orig = e3v2.cv_scores; n = {"c": 0}
        def boom(*a, **k):
            n["c"] += 1
            if n["c"] == 13: raise KeyboardInterrupt
            return orig(*a, **k)
        e3v2.cv_scores = boom
        try: e3v2.run(["length_lr"], n_perm=4)
        except KeyboardInterrupt: pass
        e3v2.cv_scores = orig; e3v2.run(["length_lr"], n_perm=4)
    finally:
        e3v2.OUT = out0
    a = json.load(open(tmp_path / "A/length_lr/results.json")); b = json.load(open(tmp_path / "B/length_lr/results.json"))
    assert a == b
