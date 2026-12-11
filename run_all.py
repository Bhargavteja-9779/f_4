#!/usr/bin/env python3
"""Single entry point (v2).
  python run_all.py --mode quick   # minutes on CPU: every code path on a small subsample -> results/quick/
  python run_all.py --mode full    # build data, E1-E4 and E2/E3 development runs, statistics, tables, figures (resumes via DONE markers)
  python run_all.py --mode full --release --reason "<why>"   # also the one logged external evaluation
Prerequisites: scripts/setup_env.sh (tools), python scripts/get_data_rprot.py (data + checksums),
PYTHONPATH=src python -m rprot.build_sets && python -m rprot.splits (deterministic; outputs committed)."""
import argparse, os, sys, subprocess
ROOT = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ROOT, "src"))
E2 = ["pfam_rule", "length_lr", "blast_nn", "esm8m_lr", "esm35m_lr", "rf_aacdpc", "svm_cksaap"]
E3 = ["length_lr", "esm8m_lr", "esm35m_lr", "rf_aacdpc", "svm_cksaap", "blast_nn"]
def sh(*c): subprocess.run([sys.executable, *c], check=True, cwd=ROOT)
def main():
    a = argparse.ArgumentParser(); a.add_argument("--mode", choices=["quick", "full"], default="quick")
    a.add_argument("--release", action="store_true"); a.add_argument("--reason", default=""); a.add_argument("--methods", nargs="*")
    x = a.parse_args()
    if x.release and not x.reason: sys.exit("--release requires --reason")
    if x.mode == "quick":
        from rprot import quick; quick.run(); return
    from rprot import e1e4v2, e2v2, e3v2, blast_prep
    blast_prep.v2_allvsall()
    e1e4v2.e1(); e1e4v2.e4()
    for m in (x.methods or E2): e2v2.run(m)
    e3v2.run([m for m in (x.methods or E3) if m in E3])
    from rprot import e5_ablation; e5_ablation.run("E5 prereg A9 (run_all)"); e5_ablation.run_lrr("E5 LRR prereg A10 (run_all)")
    if x.release:
        from rprot import release_v2; release_v2.run(x.reason)
    sh("scripts/compute_statistics_v2.py"); sh("scripts/make_tables.py"); sh("scripts/make_figures.py")
    sh("scripts/secondary_metrics.py"); sh("scripts/audit_summary.py"); sh("scripts/locked_sensitivity.py")
    sh("scripts/render_manuscript.py"); sh("scripts/check_numbers.py"); sh("scripts/style_lint.py")
if __name__ == "__main__": main()
