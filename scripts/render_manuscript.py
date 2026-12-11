#!/usr/bin/env python3
"""Fill {{path.to.value|fmt}} placeholders in manuscript/manuscript_src.md from results/statistics.json -> manuscript/manuscript.md.
fmt: f2,f3 (decimals), pct0/pct1 (percent), int, ci3 (for [lo,hi] or [pt,lo,hi] lists -> 'lo–hi'), pt3 (first element of list)."""
import json, re, sys
S = json.load(open("results/statistics_v2.json")); S["v1"] = json.load(open("results/statistics_v1.json"))
import os as _os
if _os.path.exists("results/secondary_metrics.json"): S["sec"] = json.load(open("results/secondary_metrics.json"))
if _os.path.exists("results/e5_ablation.json"): S["e5"] = json.load(open("results/e5_ablation.json"))
if _os.path.exists("results/fps_audit_summary.json"): S["audit"] = json.load(open("results/fps_audit_summary.json"))
if _os.path.exists("results/sensitivity_locked.json"): S["sl"] = json.load(open("results/sensitivity_locked.json"))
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
    if f == "pt3": return f"{v[0]:.3f}"
    if f == "p": return "<0.001" if v < 0.001 else f"{v:.3f}"
    return str(v)
src = open("manuscript/manuscript_src.md").read(); missing = []
def sub(m):
    path, f = (m.group(1).split("|") + ["raw"])[:2]
    try: return fmt(get(path.strip()), f.strip())
    except Exception as e: missing.append(path); return f"[[MISSING {path}]]"
out = re.sub(r"\{\{([^}]+)\}\}", sub, src)
out = out.replace("REFERENCES_PLACEHOLDER", open("manuscript/references/references.md").read().strip())
open("manuscript/manuscript.md", "w").write(out)
import os as _os
if _os.path.exists("manuscript/cover_letter.md"):
    cl = open("manuscript/cover_letter.md").read()
    open("manuscript/cover_letter_rendered.md", "w").write(re.sub(r"\{\{([^}]+)\}\}", sub, cl))
print(f"rendered; {len(re.findall(r'{{', src))} placeholders; missing: {missing}")
sys.exit(1 if missing else 0)
