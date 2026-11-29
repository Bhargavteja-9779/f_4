#!/usr/bin/env python3
"""D.3: sample Frontiers Original Research articles via Crossref (by ISSN, date window),
then scrape Received/Accepted/Published dates + article type + section from frontiersin.org.
Usage: sample_timelines.py <slug> <ISSN> <from-date> <until-date> <n_target> [section_substring]"""
import os, urllib.error, sys, re, csv, json, random, time, urllib.request, urllib.parse
from datetime import datetime
slug, issn, d0, d1, n_target = sys.argv[1:6]
sec_filter = sys.argv[6] if len(sys.argv) > 6 else None
n_target = int(n_target)
UA = {"User-Agent": "research-timeline-sampler/1.0"}
def get(url, t=40, tries=6):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            return urllib.request.urlopen(req, timeout=t).read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and k < tries - 1: time.sleep(5 * 2 ** k); continue
            raise
q = f"https://api.crossref.org/works?filter=issn:{issn},from-pub-date:{d0},until-pub-date:{d1},type:journal-article&rows=1000&select=DOI,title&sample=" 
# crossref 'sample' max 100; draw several samples
dois = set()
js = json.loads(get(f"https://api.crossref.org/works?filter=issn:{issn},from-pub-date:{d0},until-pub-date:{d1},type:journal-article&rows={int(os.environ.get("ROWS","400"))}&select=DOI"))
dois.update(i["DOI"] for i in js["message"]["items"])
dois = sorted(dois); random.Random(0).shuffle(dois)
out = f"journal_selection/timeline_samples/{slug}.csv"
rows = []
def pdate(x):
    return datetime.strptime(x.strip(), "%d %B %Y").date()
from concurrent.futures import ThreadPoolExecutor
def fetch(doi):
    try:
        s = get(f"https://www.frontiersin.org/articles/{doi}/full", t=30, tries=3)
    except Exception:
        return None
    m = re.search(r'Summary__dates">(.*?)Volume', s, re.S)
    if not m or "ORIGINAL RESEARCH" not in s: return None
    d = dict(re.findall(r'<p class="h5">(\w+)</p><p>([^<]+)</p>', m.group(1)))
    sec = (re.findall(r'Sec\. ([^<"]{1,80})', s) or [""])[0].strip()
    if sec_filter and sec_filter.lower() not in sec.lower(): return None
    if "Received" not in d or "Accepted" not in d: return None
    r, a = pdate(d["Received"]), pdate(d["Accepted"]); p = pdate(d["Published"]) if "Published" in d else None
    return dict(doi=doi, section=sec, article_type="Original Research", received=r, revised=d.get("Revised",""),
                accepted=a, published=p, days_sub_to_acc=(a - r).days, days_acc_to_pub=((p - a).days if p else ""))
batch = 24
for i in range(0, len(dois), batch):
    if len(rows) >= n_target: break
    with ThreadPoolExecutor(6) as ex:
        rows += [r for r in ex.map(fetch, dois[i:i+batch]) if r]
    print(slug, "screened", i+batch, "kept", len(rows), flush=True)
rows = rows[:n_target]
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(slug, "n=", len(rows), "of", len(dois), "dois screened")
