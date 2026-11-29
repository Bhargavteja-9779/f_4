#!/usr/bin/env python3
"""Verify DOIs in manuscript/references/refs_seed.tsv against Crossref; writes verification.csv.
Input columns: key<TAB>doi<TAB>expected_title_fragment"""
import csv, json, sys, time, urllib.request, urllib.parse, datetime, difflib
inp = sys.argv[1] if len(sys.argv) > 1 else "manuscript/references/refs_seed.tsv"
out = "manuscript/references/verification.csv"
done = {}
try:
    for r in csv.DictReader(open(out)): done[r["key"]] = r
except FileNotFoundError: pass
rows = []
for line in open(inp):
    if not line.strip() or line.startswith("#"): continue
    key, doi, frag = (line.rstrip("\n").split("\t") + ["", ""])[:3]
    if key in done and done[key]["status"] == "VERIFIED" and done[key]["doi"].lower() == doi.lower():
        rows.append(done[key]); continue
    rec = dict(key=key, doi=doi, expected=frag, crossref_title="", year="", container="", authors="", status="", similarity="", checked_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), source="api.crossref.org")
    try:
        if doi.lower().startswith("10.48550") or doi.lower().startswith("10.5281"):
            a = json.loads(urllib.request.urlopen("https://api.datacite.org/dois/" + urllib.parse.quote(doi), timeout=30).read())["data"]["attributes"]
            js = {"title": [a["titles"][0]["title"]], "issued": {"date-parts": [[a.get("publicationYear")]]}, "container-title": [a.get("publisher") if isinstance(a.get("publisher"), str) else "arXiv"],
                  "author": [{"family": c.get("familyName", c.get("name", "")), "given": c.get("givenName", "")} for c in a.get("creators", [])]}
            rec["source"] = "api.datacite.org"
        else:
            js = json.loads(urllib.request.urlopen(urllib.request.Request("https://api.crossref.org/works/" + urllib.parse.quote(doi), headers={"User-Agent": "ref-verifier/1.0"}), timeout=30).read())["message"]
        t = (js.get("title") or [""])[0]
        rec["crossref_title"] = t
        rec["year"] = (js.get("issued", {}).get("date-parts") or [[None]])[0][0]
        rec["container"] = (js.get("container-title") or [""])[0]
        rec["authors"] = "; ".join(f"{a.get('family','')} {a.get('given','')[:1]}" for a in js.get("author", [])[:8])
        import re as _re, unicodedata as _ud
        norm = lambda x: _re.sub(r"\s+", " ", _re.sub(r"<[^>]+>", "", _ud.normalize("NFKC", x)).replace("\u2010", "-").replace("\u2011", "-").replace("\u2013", "-")).strip()
        t = norm(t); frag = norm(frag); rec["crossref_title"] = t
        sim = difflib.SequenceMatcher(None, frag.lower(), t.lower()[:len(frag) + 20]).ratio() if frag else 1.0
        rec["similarity"] = round(sim, 2)
        rec["status"] = "VERIFIED" if (frag.lower() in t.lower() or sim > 0.8) else "TITLE_MISMATCH"
    except Exception as e:
        rec["status"] = f"ERROR {type(e).__name__}"
    rows.append(rec); time.sleep(0.2)
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
bad = [r for r in rows if r["status"] != "VERIFIED"]
print(f"{len(rows)} refs, {len(rows)-len(bad)} verified"); [print("  ", r["key"], r["doi"], r["status"], "|", r["crossref_title"][:90]) for r in bad]
