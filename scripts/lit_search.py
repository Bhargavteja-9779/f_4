#!/usr/bin/env python3
"""E.1 search helper: query OpenAlex (and optionally Europe PMC), print top hits, append to literature/search_log.csv."""
import sys, json, csv, datetime, urllib.request, urllib.parse, os
q = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 10; src = sys.argv[3] if len(sys.argv) > 3 else "openalex"
hits = []
if src == "openalex":
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode({"search": q, "per-page": n, "select": "doi,title,publication_year,primary_location,cited_by_count"})
    js = json.loads(urllib.request.urlopen(url, timeout=30).read()); total = js["meta"]["count"]
    for w in js["results"]:
        s = ((w.get("primary_location") or {}).get("source") or {}).get("display_name")
        hits.append((w["publication_year"], w["cited_by_count"], w["title"], s, w["doi"]))
else:
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode({"query": q, "format": "json", "pageSize": n})
    js = json.loads(urllib.request.urlopen(url, timeout=30).read()); total = js["hitCount"]
    for w in js["resultList"]["result"]:
        hits.append((w.get("pubYear"), w.get("citedByCount"), w.get("title"), w.get("journalTitle"), w.get("doi")))
print("TOTAL", total)
for h in hits: print(*h, sep=" | ")
p = os.path.join(os.path.dirname(__file__), "..", "literature", "search_log.csv"); new = not os.path.exists(p)
with open(p, "a", newline="") as f:
    w = csv.writer(f)
    if new: w.writerow(["date_utc", "source", "query", "total_hits", "top_hits"])
    w.writerow([datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), src, q, total, " || ".join(f"{h[0]} {h[2]} [{h[4]}]" for h in hits[:5])])
