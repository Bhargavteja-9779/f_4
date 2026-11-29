#!/usr/bin/env python3
"""Download all public datasets into data/raw/ and verify SHA-256 checksums (data/checksums.sha256).
Usage: python scripts/get_data.py [--write-checksums] [--skip-large]
Sources (all public):
  SoyNAM 1.6.2  (CRAN, GPL-3; data from Diers et al. 2018, Song et al. 2017)
  BGLR 1.1.4    (CRAN, GPL-3; CIMMYT wheat data from Crossa et al. 2010)
  EasyGeSe      (Zenodo record 15348871, CC-BY-4.0; Quesada-Traver et al. 2025)
"""
import hashlib, os, sys, tarfile, urllib.request, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "raw"); os.makedirs(RAW, exist_ok=True)
Z = "https://zenodo.org/records/15348871/files/{}?download=1"
FILES = {
    "SoyNAM_1.6.2.tar.gz": "https://cran.r-project.org/src/contrib/SoyNAM_1.6.2.tar.gz",
    "BGLR_1.1.4.tar.gz": "https://cran.r-project.org/src/contrib/BGLR_1.1.4.tar.gz",
}
FALLBACK = {"SoyNAM_1.6.2.tar.gz": "https://cran.r-project.org/src/contrib/Archive/SoyNAM/SoyNAM_1.6.2.tar.gz",
            "BGLR_1.1.4.tar.gz": "https://cran.r-project.org/src/contrib/Archive/BGLR/BGLR_1.1.4.tar.gz"}
EGS = ["rice", "wheatG", "lentil", "bean", "pine", "maize"]
LARGE = {"maizeX.csv"}
for sp in EGS:
    for part in ("X.csv", "Y.csv", "Z.json"):
        FILES[f"egs_{sp}{part}"] = Z.format(f"{sp}{part}")
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def fetch(name, url):
    dst = os.path.join(RAW, name)
    if os.path.exists(dst) and os.path.getsize(dst) > 0: return dst
    for u in [url] + ([FALLBACK[name]] if name in FALLBACK else []):
        for k in range(4):
            try:
                tmp = dst + ".part"; urllib.request.urlretrieve(u, tmp); os.replace(tmp, dst); return dst
            except Exception as e:
                print(f"  retry {k} {u}: {e}"); time.sleep(3 * 2 ** k)
    raise SystemExit(f"HUMAN BLOCKER: cannot download {name} from {url}; upload it to data/raw/{name}")
def main():
    write = "--write-checksums" in sys.argv; skip_large = "--skip-large" in sys.argv
    ck_path = os.path.join(ROOT, "data", "checksums.sha256")
    known = dict(l.split()[::-1] for l in open(ck_path)) if os.path.exists(ck_path) else {}
    out, bad = {}, []
    for name, url in FILES.items():
        if skip_large and name.replace("egs_", "") in LARGE: print("skip", name); continue
        p = fetch(name, url); h = sha(p); out[name] = h
        if name in known and known[name] != h: bad.append(name)
        print(f"{name:28s} {os.path.getsize(p)/1e6:9.1f} MB  {h[:16]}  {'OK' if known.get(name)==h else ('NEW' if name not in known else 'MISMATCH')}")
    for tgz in ("SoyNAM_1.6.2.tar.gz", "BGLR_1.1.4.tar.gz"):
        with tarfile.open(os.path.join(RAW, tgz)) as t:
            t.extractall(RAW, members=[m for m in t.getmembers() if "/data/" in m.name and m.isfile()], filter="data")
    if write:
        known.update(out)
        with open(ck_path, "w") as f:
            for k in sorted(known): f.write(f"{known[k]}  {k}\n")
        print("checksums written")
    if bad: raise SystemExit(f"CHECKSUM MISMATCH: {bad}")
if __name__ == "__main__":
    main()
