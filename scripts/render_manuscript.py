#!/usr/bin/env python3
"""Fill {{path.to.value|fmt}} placeholders in manuscript/manuscript_src.md from results/statistics.json -> manuscript/manuscript.md.
fmt: f2,f3 (decimals), pct0/pct1 (percent), int, ci3 (for [lo,hi] or [pt,lo,hi] lists -> 'lo–hi'), pt3 (first element of list)."""
import json, re, sys
S = json.load(open("results/statistics_v2.json")); S["v1"] = json.load(open("results/statistics_v1.json"))
def get(path):
    cur = S
    for part in re.split(r"\.(?![^\[]*\])", path):
        m = re.fullmatch(r"(.+?)\[(.+)\]", part)
        if m: cur = cur[m.group(1)][m.group(2)]
        elif isinstance(cur, list): cur = cur[int(part)]
        else: cur = cur[part]
    return cur
def fmt(v, f):
    if f == "int": return f"{int(round(v)):,}"
    if f.startswith("pct"): return f"{100 * v:.{int(f[3:])}f}%"
    if f.startswith("f"): return f"{v:.{int(f[1:])}f}"
    if f == "ci3": lo, hi = (v[-2], v[-1]); return f"{lo:.3f}–{hi:.3f}"
    if f == "ci1pct": lo, hi = (v[-2], v[-1]); return f"{100*lo:.1f}–{100*hi:.1f}%"
    if f == "ci0pct": lo, hi = (v[-2], v[-1]); return f"{100*lo:.0f}–{100*hi:.0f}%"
    if f == "ci0": lo, hi = (v[-2], v[-1]); return f"{lo:.0f}–{hi:.0f}"
    if f == "ci1s": lo, hi = (v[-2] / 1000, v[-1] / 1000); return f"{lo:.1f}–{hi:.1f}"   # ms -> s (R06-1 timing)
    if f == "ci2": lo, hi = (v[-2], v[-1]); return f"≈{lo:.2f}" if f"{lo:.2f}" == f"{hi:.2f}" else f"{lo:.2f}–{hi:.2f}"
    if f == "pt3": return f"{v[0]:.3f}"
    if f == "pt2lo": return f"{v[0]:.2f}"   # lower end of a range (R10-3 abstract)
    if f == "p": return "<0.001" if v < 0.001 else f"{v:.3f}"
    return str(v)
src = open("manuscript/manuscript_src.md").read(); missing = []
def sub(m):
    path, f = (m.group(1).split("|") + ["raw"])[:2]
    try: return fmt(get(path.strip()), f.strip())
    except Exception as e: missing.append(path); return f"[[MISSING {path}]]"
out = re.sub(r"\{\{([^}]+)\}\}", sub, src)
out = out.replace("REFERENCES_PLACEHOLDER", open("manuscript/references/references.md").read().strip())
import glob as _glob, os
if "FRONTMATTER_COUNTS" in out:   # R09-4: first-page word/figure/table count statement (Introduction..Conclusion)
    _body = re.sub(r"## (Abstract|References|Figure legends|Tables|Data Availability Statement|Ethics|Author Contributions|Funding|Acknowledgments|Conflict).*?(?=\n## |\Z)", "", out.split("## Introduction", 1)[1].split("## Data Availability Statement")[0], flags=re.S)
    _nfig = len(_glob.glob("figures/fig*_*.png")); _ntab = len({re.match(r"table(\d+)", os.path.basename(f)).group(1) for f in _glob.glob("tables/table*.csv")})
    out = out.replace("FRONTMATTER_COUNTS", f"Main-text word count (Introduction to Conclusion): {len(_body.split()):,}. Figures: {_nfig}. Tables: {_ntab}.")
open("manuscript/manuscript.md", "w").write(out)
import os as _os
if _os.path.exists("manuscript/cover_letter.md"):
    cl = open("manuscript/cover_letter.md").read()
    open("manuscript/cover_letter_rendered.md", "w").write(re.sub(r"\{\{([^}]+)\}\}", sub, cl))
print(f"rendered; {len(re.findall(r'{{', src))} placeholders; missing: {missing}")
sys.exit(1 if missing else 0)
