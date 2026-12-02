#!/usr/bin/env python3
"""Rebuild REVIEW/issues.csv (id, round, severity, summary, status, fix_commit, evidence_file) as the union of every
REVIEW/issues_R<nn>.csv, with status taken from the most recent verifier file (REVIEW/issues_verified*.csv, J.3b).
Authors never set status; only verifier files do. Unverified issues are 'open'."""
import csv, glob, os, re
rows = {}
for f in sorted(glob.glob("REVIEW/issues_R*.csv")+glob.glob("REVIEW/issues_V*.csv")):
    rnd = re.search(r"issues_(R\d+\w*|V\d+)\.csv", f).group(1)
    for r in csv.DictReader(open(f)):
        summ = r.get("summary") or r.get("evidence") or ""
        rows[r["id"]] = dict(id=r["id"], round=r.get("round") or rnd, severity=r["severity"], summary=" ".join(summ.split())[:300],
                             status="open", fix_commit="", evidence_file=f)
for f in sorted(glob.glob("REVIEW/issues_verified*.csv")):           # later verifier files override earlier ones
    for r in csv.DictReader(open(f)):
        if r["id"] in rows:
            rows[r["id"]]["status"] = r.get("verifier_status", "open"); rows[r["id"]]["fix_commit"] = r.get("fix_commit", "")
            rows[r["id"]]["evidence_file"] = f
key = lambda i: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", i)]
with open("REVIEW/issues.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["id", "round", "severity", "summary", "status", "fix_commit", "evidence_file"]); w.writeheader()
    for k in sorted(rows, key=key): w.writerow(rows[k])
from collections import Counter
c = Counter((r["severity"], r["status"]) for r in rows.values()); print(len(rows), dict(c))
