#!/usr/bin/env python3
"""D.4 scoring of Q1 survivors. Fit/similarity/risk scores are judgement scores documented in journal_comparison.md;
speed and JIF scores are computed from data."""
import json, csv
stats = json.load(open("journal_selection/timeline_stats.json"))
jif = {r["journal"]: r for r in csv.DictReader(open("journal_selection/frontiers_jif2025_table.csv"))}
names = {l.split("\t")[0]: l.split("\t")[1] for l in open("journal_selection/candidates.tsv").read().strip().split("\n")[1:]}
judg = {r["slug"]: r for r in csv.DictReader(open("journal_selection/judgement_scores.csv"))}
def speed(m): return 5 if m <= 50 else 4 if m <= 60 else 3 if m <= 70 else 2 if m <= 85 else 1
def jifs(x):
    x = float(x); return 5 if x >= 6 else 4 if x >= 5 else 3 if x >= 4 else 2 if x >= 3 else 1
rows = []
for slug, st in stats.items():
    base = slug.split("__")[0]; nm = names.get(base, slug) + ((" / Sec. " + slug.split("__")[1].replace("_", " ")) if "__" in slug else ""); j = jif.get(names.get(base, ""), {})
    q = j.get("JIF_rank_quartile", "?")
    rec = dict(slug=slug, journal=nm, JIF2025=j.get("JIF2025", "?"), quartile=q, n=st["n"], median=st["median"],
               IQR=f"{st['q1']:.0f}-{st['q3']:.0f}", le50=round(st["share_le50"], 2), le70=round(st["share_le70"], 2))
    fails = []
    if q != "Q1": fails.append("not Q1")
    if st["median"] > 70: fails.append("median>70d")
    rec["hard_filter"] = "PASS" if not fails else "FAIL: " + ", ".join(fails)
    if not fails and slug in judg and "__" not in slug:
        g = judg[slug]
        s = dict(fit=float(g["fit"]), speed=speed(st["median"]), jif=jifs(j["JIF2025"]), similarity=float(g["similarity"]), risk=float(g["risk"]))
        rec.update(s); rec["weighted"] = round(.30*s["fit"] + .25*s["speed"] + .20*s["jif"] + .15*s["similarity"] + .10*s["risk"], 2)
    rows.append(rec)
rows.sort(key=lambda r: (-r.get("weighted", 0), r["median"]))
keys = ["slug","journal","JIF2025","quartile","n","median","IQR","le50","le70","hard_filter","fit","speed","jif","similarity","risk","weighted"]
with open("journal_selection/journal_scores.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
for r in rows: print({k: r.get(k, "") for k in keys})
