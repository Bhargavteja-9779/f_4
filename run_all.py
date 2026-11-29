#!/usr/bin/env python3
"""Single entry point.
  python run_all.py --mode quick            # minutes on CPU: every code path on a small development subsample (results/quick/)
  python run_all.py --mode full             # pre-registered development experiments (E1-dev, E2, E3); resumes via DONE markers
  python run_all.py --mode full --release --reason "<why>"   # locked-test + external + proteome evaluation (logged)
"""
import argparse, os, sys, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
METHODS = ["pfam_rule", "length_lr", "rf_aacdpc", "svm_cksaap", "esm8m_lr", "esm35m_lr", "blast_nn", "dpccnn"]
def main():
    a = argparse.ArgumentParser(); a.add_argument("--mode", choices=["quick", "full"], default="quick")
    a.add_argument("--release", action="store_true"); a.add_argument("--reason", default=""); a.add_argument("--methods", nargs="*", default=METHODS)
    a.add_argument("--resume", action="store_true", default=True); x = a.parse_args()
    if x.release and not x.reason: sys.exit("--release requires --reason")
    if x.mode == "quick":
        from rprot import quick; quick.run(); return
    from rprot import prgminer_eval, e2_cv, blast_prep
    prgminer_eval.main(release=False)
    if "blast_nn" in x.methods: blast_prep.dev_allvsall()
    for m in x.methods: e2_cv.run(m)
    if x.release:
        from rprot import release; release.run(x.reason, x.methods)
if __name__ == "__main__": main()
