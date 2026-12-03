#!/usr/bin/env python3
"""E.6.4 gate: compare benchmark/our_scores.csv (latest row or --version) with benchmark/rubric_scores.csv.
Writes benchmark/benchmark_report_v<k>.md."""
import sys, csv, numpy as np, datetime
ITEMS = ["novelty","gap","datasets","baselines","ablation","statistics","robustness","interpretability","reproducibility","significance","clarity"]
ref = list(csv.DictReader(open("benchmark/rubric_scores.csv")))
ours = list(csv.DictReader(open("benchmark/our_scores.csv")))
k = sys.argv[1] if len(sys.argv) > 1 else ours[-1]["version"]
o = [r for r in ours if r["version"] == k][-1]
redundant = o.get("redundancy_check", "")
L = [f"# Benchmark report v{k} — generated {datetime.date.today()} by scripts/benchmark_compare.py", "",
     f"Our paper state scored: {o['state']} (scorer: {o['scorer']})", "",
     "| item | ref median | ref P75 | ours | >= median | >= P75 |", "|---|---|---|---|---|---|"]
ge_med_all, ge75 = True, []
for it in ITEMS:
    v = np.array([float(r[it]) for r in ref if r[it] not in ("", "NA")])
    med, p75 = np.median(v), np.percentile(v, 75); s = float(o[it])
    a, b = s >= med, s >= p75
    ge_med_all &= a
    if b: ge75.append(it)
    L.append(f"| {it} | {med:g} | {p75:g} | {s:g} | {'yes' if a else 'NO'} | {'yes' if b else 'no'} |")
tot_ref = np.mean([sum(float(r[i]) for i in ITEMS) for r in ref]); tot = sum(float(o[i]) for i in ITEMS)
cond2 = "novelty" in ge75 and len([i for i in ge75 if i != "novelty"]) >= 2
cond3 = redundant.lower().lstrip().startswith(("no reference", "not redundant"))   # scorer verdict must open with an explicit non-redundancy statement
passed = ge_med_all and cond2 and cond3
L += ["", f"Total: ours {tot:g} vs reference mean {tot_ref:.2f} (max 55).",
      f"Condition 1 (every item >= median): {'PASS' if ge_med_all else 'FAIL'}",
      f"Condition 2 (novelty and >=2 others >= P75): {'PASS' if cond2 else 'FAIL'} (items >= P75: {', '.join(ge75)})",
      f"Condition 3 (no same-task reference makes contribution redundant): {'PASS' if cond3 else 'FAIL'} — {redundant}",
      "", f"GATE: {'PASSED' if passed else 'FAILED'}", "", "Notes: " + o.get("notes", "")]
open(f"benchmark/benchmark_report_v{k}.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
