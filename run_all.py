#!/usr/bin/env python3
"""Single entry point (v2).
  python run_all.py --mode quick   # minutes on CPU: every code path on a small subsample -> results/quick/
  python run_all.py --mode full    # build data, E1-E6, E2/E3 runs incl. S-A8 and A10, audits, timing, statistics, tables, figures (resumes via DONE markers)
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
    ext = os.path.join(ROOT, "external", "PRGminer")   # reproducibility: clone the released model if missing (R08)
    if not os.path.isdir(ext):
        subprocess.run(["git", "clone", "-q", "https://github.com/usubioinfo/PRGminer", ext], check=True, env={**os.environ, "GIT_LFS_SKIP_SMUDGE": "1"})
        subprocess.run(["git", "-C", ext, "checkout", "-q", "15322bf61fc08bc8efcc534a60fc4f134f00981b"], check=True)
    # ensure_prgminer
    if x.mode == "quick":
        from rprot import quick; quick.run(); return
    from rprot import e1e4v2, e2v2, e3v2, blast_prep
    blast_prep.v2_allvsall()
    e1e4v2.e1(); e1e4v2.e4()
    for m in (x.methods or E2): e2v2.run(m)
    for m in ("pfam_rule", "length_lr", "blast_nn"): e2v2.run(m, protocols=("cluster40", "cluster60", "cluster90"))   # A1 item 8 identity sensitivity
    e3v2.run([m for m in (x.methods or E3) if m in E3])
    # S-A8 sensitivity: identical E3 design refitted without the largest clu30 cluster (separate process: flag read at import)
    subprocess.run([sys.executable, "-m", "rprot.e3v2", *[m for m in (x.methods or E3) if m in E3]], check=True, cwd=ROOT,
                   env={**os.environ, "E3_DROP_DOMINANT": "1", "PYTHONPATH": os.path.join(ROOT, "src")})
    from rprot import e5                                  # E5 crop proteomes (amendment A7)
    for sp in e5.SPECIES: e5.run(sp)
    from rprot import e6                                  # E6 perturbation attribution of the released model (amendment A9)
    e6.run()
    # amendment A10 (R08-3): larger ESM2 models in E3 (A6 + S-A8), N_dev_near contamination sensitivity (+ E3 without them), E6 encoding check
    A10 = [m for m in ("esm150m_lr", "esm650m_lr") if not x.methods or m in x.methods]
    for env in ({}, {"E3_DROP_DOMINANT": "1"}):
        subprocess.run([sys.executable, "-m", "rprot.e3v2", *A10], check=True, cwd=ROOT, env={**os.environ, **env, "PYTHONPATH": os.path.join(ROOT, "src")})
    sh("scripts/a10_contamination.py")
    subprocess.run([sys.executable, "-m", "rprot.e3v2", "length_lr", "blast_nn", "esm8m_lr", "esm35m_lr"], check=True, cwd=ROOT,
                   env={**os.environ, "E3_EXCLUDE_NDEV_NEAR": "1", "PYTHONPATH": os.path.join(ROOT, "src")})
    sh("scripts/a10_e6_encoding.py"); sh("scripts/leakage_audit.py"); sh("scripts/timing.py", "--esm-throughput")
    sh("scripts/audit_prgdb.py"); sh("scripts/fps_audit_summary.py"); sh("scripts/error_analysis.py"); sh("scripts/make_tableS2_locked.py"); sh("scripts/e3_extra.py"); sh("scripts/e3_dominant_cluster.py"); sh("scripts/phase2_kinases.py"); sh("scripts/e3_strata.py")
    if x.release:
        from rprot import release_v2; release_v2.run(x.reason)
    sh("scripts/compute_statistics_v2.py"); sh("scripts/secondary_v2.py")   # secondary reads E1/E4 statistics, then feeds back
    sh("scripts/compute_statistics_v2.py"); sh("scripts/make_tables.py"); sh("scripts/make_figures.py")
    sh("scripts/render_manuscript.py"); sh("scripts/check_numbers.py"); sh("scripts/style_lint.py")
if __name__ == "__main__": main()
