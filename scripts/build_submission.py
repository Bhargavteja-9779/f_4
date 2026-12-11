#!/usr/bin/env python3
"""Assemble submission/Target_Journal_Submission.zip from the committed repo artifacts.
Reproducible: run after the pipeline + DOCX/PDF + cover letter are built. Prints the file list."""
import os, glob, zipfile, shutil

ROOT = "Target_Journal_Submission"
OUT = "submission/Target_Journal_Submission.zip"
os.makedirs("submission", exist_ok=True)

def add(z, src, arc):
    if os.path.isfile(src):
        z.write(src, f"{ROOT}/{arc}")

members = []
# journal_selection/
members += [(p, p) for p in glob.glob("journal_selection/**/*", recursive=True) if os.path.isfile(p)]
# manuscript/
for f in ["Final_Manuscript.docx", "Final_Manuscript.pdf", "cover_letter.docx",
          "cover_letter_rendered.md", "AUTHOR_VERIFICATION_CHECKLIST.md"]:
    members.append((f"manuscript/{f}", f"manuscript/{f}"))
members.append(("manuscript/manuscript.md", "manuscript/manuscript_rendered.md"))
# code/
for d in ["src", "experiments", "tests", "scripts"]:
    members += [(p, f"code/{p}") for p in glob.glob(f"{d}/**/*", recursive=True)
                if os.path.isfile(p) and "__pycache__" not in p]
for f in ["run_all.py", "requirements.txt", "README.md"]:
    members.append((f, f"code/{f}"))
# results/
for f in ["raw_results_v2.csv", "statistics_v2.json", "secondary_metrics.json",
          "e5_ablation.json", "fps_audit_summary.json", "sensitivity_locked.json",
          "test_access_log.csv"]:
    members.append((f"results/{f}", f"results/{f}"))
members += [(p, f"results/{os.path.relpath(p, 'results')}") for p in glob.glob("results/release_v2/**/*", recursive=True) if os.path.isfile(p)]
# figures/ (png + tiff)
members += [(p, p) for p in glob.glob("figures/fig*_*.png") + glob.glob("figures/fig*_*.tiff")]
# tables/
members += [(p, p) for p in glob.glob("tables/table*.*")]
# supplementary/
members += [(p, p) for p in glob.glob("supplementary/*.csv")]
# data/
for f in ["DATASETS.md", "LEAKAGE_AUDIT.md", "checksums_rprot.sha256"]:
    members.append((f"data/{f}", f"data/{f}"))
# REVIEW/
members += [(p, p) for p in glob.glob("REVIEW/*.md") + glob.glob("REVIEW/*.csv")]
# experiments prereg is already under code/experiments; also surface PREREGISTRATION at top
members.append(("experiments/PREREGISTRATION.md", "PREREGISTRATION.md"))
members.append(("submission/MANIFEST.md", "MANIFEST.md"))

seen = set(); n = 0
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for src, arc in members:
        if arc in seen or not os.path.isfile(src): continue
        seen.add(arc); add(z, src, arc); n += 1
print(f"wrote {OUT} with {n} files")
# quick category counts
import collections
cat = collections.Counter(a.split("/")[0] for a in seen)
print("by top dir:", dict(cat))
for key in ("figures", "supplementary", "tables"):
    print(key, sorted(a for a in seen if a.startswith(key + "/")))
