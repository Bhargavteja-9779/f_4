#!/usr/bin/env python3
"""Print abstract (OpenAlex inverted index, fallback Europe PMC) for DOIs given as args."""
import sys, json, urllib.request, urllib.parse
for doi in sys.argv[1:]:
    doi = doi.replace("https://doi.org/", "")
    try:
        w = json.loads(urllib.request.urlopen("https://api.openalex.org/works/doi:" + urllib.parse.quote(doi), timeout=30).read())
        inv = w.get("abstract_inverted_index") or {}
        pos = sorted((p, t) for t, ps in inv.items() for p in ps)
        ab = " ".join(t for _, t in pos)
        if not ab:
            js = json.loads(urllib.request.urlopen("https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode({"query": f'DOI:"{doi}"', "format": "json", "resultType": "core"}), timeout=30).read())
            r = js["resultList"]["result"]; ab = r[0].get("abstractText", "") if r else ""
        print(f"### {doi} | {w.get('publication_year')} | {w.get('title')}\n{ab}\n")
    except Exception as e:
        print(f"### {doi} ERROR {e}\n")
