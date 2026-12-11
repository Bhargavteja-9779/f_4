#!/usr/bin/env python3
"""Summarise the Frontiers in Plant Science ML-article audit (Supplementary Table S4) into
results/fps_audit_summary.json, so the counts cited in the manuscript trace to a machine-generated
file rather than being typed literals. Reads supplementary/tableS4_fps_predictor_audit.csv.

Columns used:
  homology_controlled_split : the article's train/test split; 'NA' when it posed no such split.
  hard_negatives            : the article's negative set; 'NA' when it posed no positive/negative task.
A value starting 'y' means the control was present; 'n' means it was absent (but a split/negatives
existed); 'NA' means the article did not pose a comparable task at all (atlas, ranking, pipeline)."""
import csv, json, os

rows = list(csv.DictReader(open("supplementary/tableS4_fps_predictor_audit.csv")))

def cat(v):
    v = (v or "").strip().lower()
    if v.startswith("na"): return "na"
    if v.startswith("y"): return "y"
    if v.startswith("n"): return "n"
    return "other"

split = [cat(r["homology_controlled_split"]) for r in rows]
neg = [cat(r["hard_negatives"]) for r in rows]

# Published-year span, read from the reference-set table (robust to date format: take the last 4-digit year).
import re as _re
ref = list(csv.DictReader(open("supplementary/tableS4_fps_reference_set.csv")))
years = [int(_re.findall(r"(\d{4})", r.get("published", ""))[-1]) for r in ref if _re.findall(r"(\d{4})", r.get("published", ""))]

out = {
    "n_articles": len(rows),
    "year_min": min(years) if years else None,
    "year_max": max(years) if years else None,
    "n_with_split": sum(c != "na" for c in split),
    "n_split_identity_clustered": sum(c == "y" for c in split),
    "n_with_negatives": sum(c != "na" for c in neg),
    "n_negatives_domain_sharing": sum(c == "y" for c in neg),
    "source": "supplementary/tableS4_fps_predictor_audit.csv",
    "note": ("Convenience sample of recent Frontiers in Plant Science Original Research articles applying "
             "machine learning to plant molecular sequences; heterogeneous (classifiers, ranking and "
             "link-prediction models, annotation atlases), so not all pose a positive/negative task."),
}
os.makedirs("results", exist_ok=True)
json.dump(out, open("results/fps_audit_summary.json", "w"), indent=1)
print("wrote results/fps_audit_summary.json:", json.dumps(out))
