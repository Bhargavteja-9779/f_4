#!/usr/bin/env python3
"""Harvard (Frontiers author-year) reference list from Crossref/DataCite metadata of verified DOIs, restricted to works cited in
manuscript/manuscript_src.md (first-author surname + year match). Writes manuscript/references/references.md and reports
uncited/unmatched citations."""
import json, os, re, csv, time, urllib.request, urllib.parse, urllib.error, unicodedata
C = "manuscript/references/crossref_cache.json"; cache = json.load(open(C)) if os.path.exists(C) else {}
def meta(doi):
    if doi in cache and "published-print" in cache[doi]: return cache[doi]
    if doi.lower().startswith(("10.48550", "10.5281")):
        a = json.loads(urllib.request.urlopen("https://api.datacite.org/dois/" + urllib.parse.quote(doi), timeout=30).read())["data"]["attributes"]
        m = {"author": [{"family": c.get("familyName", c.get("name", "")), "given": c.get("givenName", "")} for c in a["creators"]], "title": [a["titles"][0]["title"]],
             "container-title": ["arXiv" if "arxiv" in doi.lower() else "Zenodo"], "issued": {"date-parts": [[a["publicationYear"]]]}, "published-print": None}
    else:
        for k in range(6):
            try:
                m = json.loads(urllib.request.urlopen(urllib.request.Request("https://api.crossref.org/works/" + urllib.parse.quote(doi), headers={"User-Agent": "refbuilder/1.0"}), timeout=30).read())["message"]; break
            except urllib.error.HTTPError as e:
                if e.code == 429: time.sleep(5 * 2 ** k)
                else: raise
        time.sleep(1)
    keep = {k: m.get(k) for k in ["author", "title", "container-title", "issued", "published-print", "volume", "issue", "page", "article-number"]}
    cache[doi] = keep; json.dump(cache, open(C, "w"), indent=0); return keep
# Manual corrections of Crossref metadata defects, checked against the publisher pages (R11-15, R00-10)
FIX_TITLE = {"10.1038/nature05286": "The plant immune system",
             "10.1016/S1097-2765(00)80265-8": "FLS2: an LRR receptor-like kinase involved in the perception of the bacterial elicitor flagellin in Arabidopsis",
             "10.1126/science.270.5243.1804": "A receptor kinase-like protein encoded by the rice disease resistance gene, Xa21"}
FIX_AUTHORS = {"10.1093/nar/25.17.3389": "Altschul SF, Madden TL, Schäffer AA, Zhang J, Zhang Z, Miller W, et al."}
PREPRINT = {"10.1101/2023.11.25.568625": "bioRxiv [preprint]", "10.64898/2026.10.21.760626": "bioRxiv [preprint]", "10.64898/2026.11.04.764373": "bioRxiv [preprint]", "10.64898/2026.11.18.767483": "bioRxiv [preprint]", "10.48550/arxiv.2609.10193": "arXiv [preprint]"}
def _moji(t):
    for a, b in (("â€œ", "“"), ("â€\x9d", "”"), ("â€", "”"), ("â€™", "’"), ("â€“", "–")): t = t.replace(a, b)
    return t
def strip(s): return re.sub(r"^The ", "", re.sub(r"<[^>]+>", "", unicodedata.normalize("NFKC", s or "")).strip())
def fmt(m, doi):
    au = m.get("author") or []
    if au and not strip(au[0].get("family") or au[0].get("name")): au = [{"family": "UniProt Consortium"}]
    names = [f"{strip(a.get('family') or a.get('name'))} {''.join(p[0] for p in re.split(r'[ .-]+', strip(a.get('given',''))) if p)}".strip() for a in au]
    who = ", ".join(names[:6]) + (", et al." if len(names) > 6 else "")
    y = ((m.get("published-print") or {}).get("date-parts", [[None]])[0][0]) or (m.get("issued") or {}).get("date-parts", [[None]])[0][0]   # print (issue) year when it exists (R00-10)
    t = " ".join(_moji(strip((m.get("title") or [""])[0])).split()).rstrip("."); j = strip((m.get("container-title") or [""])[0])
    t = FIX_TITLE.get(doi, t); j = PREPRINT.get(doi, j) or j
    if doi in FIX_AUTHORS: who = FIX_AUTHORS[doi]
    vol = m.get("volume") or ""; pg = m.get("page") or m.get("article-number") or ""
    tail = f" {vol}" if vol else ""; tail += f", {pg}" if pg else ""
    return f"{who} ({y}). {t}. *{j}*{tail}. doi: {doi}", (strip(au[0].get("family") or au[0].get("name")) if au else ""), y
src = open("manuscript/manuscript_src.md").read().split("## References")[0]
refs = []
for r in csv.DictReader(open("manuscript/references/verification.csv")):
    if r["status"] != "VERIFIED": continue
    m = meta(r["doi"]); txt, sur, y = fmt(m, r["doi"])
    sur_ascii = unicodedata.normalize("NFKD", sur).encode("ascii", "ignore").decode()
    pat = rf"({re.escape(sur)}|{re.escape(sur_ascii)})[^()]{{0,60}}?,? {y}[a-z]?\b"
    if sur and re.search(pat, src): refs.append((sur_ascii.lower(), y, txt, r["key"]))
for r in csv.DictReader(open("manuscript/references/manual_verification.csv")):
    k = r["key"]; sur = r["citation"].split()[0].rstrip(","); yr = int(r["citation"].split("(")[1][:4])
    if re.search(rf"{sur}[^()]{{0,30}}{yr}", src): refs.append((sur.lower(), yr, r["citation"] + f". {r['url']}", k))
refs.sort(key=lambda t: (t[0], t[1] or 0, t[2]))
from collections import Counter
cnt = Counter((t[0], t[1]) for t in refs); seen = Counter(); out = []
for t in refs:
    if cnt[(t[0], t[1])] > 1:
        suf = "abcdefgh"[seen[(t[0], t[1])]]; seen[(t[0], t[1])] += 1
        t = (t[0], t[1], t[2].replace(f"({t[1]})", f"({t[1]}{suf})", 1), t[3])
    out.append(t)
refs = out
open("manuscript/references/references.md", "w").write("\n\n".join(t[2] for t in refs) + "\n")
cites = set(re.findall(r"([A-Z][A-Za-zÀ-ÿ'\-]+)(?: et al\.| and (?:van der |van |de )?[A-Z][A-Za-zÀ-ÿ'\-]+)?,? (\d{4})[a-z]?", src))
have = {(unicodedata.normalize("NFKD", t[2].split()[0].rstrip(",")).encode("ascii","ignore").decode(), str(t[1])) for t in refs}
have |= {(t[2].split()[0].rstrip(","), str(t[1])) for t in refs}
have |= {("Consortium", str(t[1])) for t in refs if "Consortium" in t[2].split("(")[0]} | {("García", str(t[1])) for t in refs if t[2].startswith("Calle")}
unmatched = sorted(c for c in cites if (unicodedata.normalize("NFKD", c[0]).encode("ascii","ignore").decode(), c[1]) not in have and (c[0], c[1]) not in have and c[0] not in ("Section", "Figure", "Table", "PREREGISTRATION", "November"))
print(f"{len(refs)} references written; in-text citations without a reference entry: {unmatched}")
