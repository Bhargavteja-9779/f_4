#!/usr/bin/env python3
"""I.3: every number in the rendered manuscript (or DOCX) must come from a placeholder or be whitelisted (years, section/figure/table
numbers, counts written in Methods that are recorded in results files). Strategy: render twice — numbers present in manuscript.md but
absent from the placeholder-free source are placeholder-derived; numbers literally typed in the source must appear in results/*.json|csv
or be in the whitelist file manuscript/number_whitelist.txt (each with a provenance note)."""
import re, glob, sys
src = open("manuscript/manuscript_src.md").read()
src_np = re.sub(r"\{\{[^}]+\}\}", " ", src); src_np = re.sub(r"## References.*?(?=## Figure legends|$)", " ", src_np, flags=re.S)
src_np = re.sub(r"\[[^\]]*\]\([^)]*\)", " ", src_np)               # links
src_np = re.sub(r"10\.\d{4,9}/\S+", " ", src_np)                    # DOIs
src_np = re.sub(r"\([^()]*[A-Z][^()]*\b(?:19|20)\d{2}[a-z]?\b[^()]*\)", " ", src_np)  # author-year citations
src_np = re.sub(r"[A-Z][\w\-]+(?: et al\.| and [A-Z][\w\-]+)?,? (?:19|20)\d{2}[a-z]?", " ", src_np)
typed = set(re.findall(r"(?<![\w.])\d+(?:\.\d+)?(?![\w.])", src_np))
corpus = " ".join(open(f).read() for f in glob.glob("results/**/*.json", recursive=True) + glob.glob("results/*.csv") + glob.glob("data/processed/*.json") + glob.glob("tables/*.csv"))
wl = {l.split()[0] for l in open("manuscript/number_whitelist.txt") if l.strip() and not l.startswith("#")} if glob.glob("manuscript/number_whitelist.txt") else set()
bad = []
for n in sorted(typed, key=lambda x: float(x)):
    if n in wl: continue
    if re.search(r"(?<![\d.])" + re.escape(n) + r"(?![\d])", corpus): continue
    bad.append(n)
print(f"typed numbers: {len(typed)}; not traceable: {bad}")
print("CHECK_NUMBERS:", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
