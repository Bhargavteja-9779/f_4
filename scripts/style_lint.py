#!/usr/bin/env python3
"""Part I.2 linter for manuscript/manuscript.md: banned words, rationed words, em-dashes, sentence-length variance, repeated openers,
Results/Discussion paragraphs without numbers or citations."""
import re, sys, statistics
t = open(sys.argv[1] if len(sys.argv) > 1 else "manuscript/manuscript.md").read()
body = t.split("## References")[0]
BAN = ["delve", "tapestry", "realm", "intricate", "meticulous", "pivotal", "paramount", "seamless", "cutting-edge", "groundbreaking", "revolutionary",
       "unprecedented", "game-changer", "harness the power", "unlock", "shed light", "pave the way", "a testament to", "plays a crucial role", "plays a vital role",
       "in today's world", "in the era of", "it is worth noting", "it is important to note", "leverage"]
issues = []
low = body.lower()
for w in BAN:
    n = len(re.findall(r"\b" + re.escape(w), low))
    if n: issues.append(f"BANNED '{w}': {n}")
for w, mx in [("novel", 2), ("robust", 3), ("not only", 1)]:
    n = len(re.findall(r"\b" + w, low))
    if n > mx: issues.append(f"RATIONED '{w}': {n} > {mx}")
n_sig = len(re.findall(r"\bsignificant", low)); issues.append(f"INFO 'significant' occurrences: {n_sig} (must refer to statistical tests)")
if re.search(r"^\s*(moreover|furthermore|additionally)\b", body, re.I | re.M): pass
chains = len(re.findall(r"\b(Moreover|Furthermore|Additionally),", body))
if chains > 2: issues.append(f"CONNECTOR CHAINS (Moreover/Furthermore/Additionally): {chains}")
em = body.count("—"); pages = max(1, len(body.split()) / 500)
if em > pages: issues.append(f"EM-DASHES: {em} > {pages:.0f} (1 per page)")
if re.search(r"^In conclusion,", body, re.M): issues.append("'In conclusion,' paragraph opener")
if re.search(r"\?\s", re.sub(r"^#.*$", "", body, flags=re.M)): issues.append("RHETORICAL QUESTION? (check)")
sents = [s for s in re.split(r"(?<=[.!?])\s+", re.sub(r"^#.*$", "", body, flags=re.M)) if len(s.split()) > 3]
L = [len(s.split()) for s in sents]
issues.append(f"INFO sentences={len(L)} mean_len={statistics.mean(L):.1f} sd={statistics.pstdev(L):.1f}")
openers = {}
for s in sents: w = s.split()[0].lower(); openers[w] = openers.get(w, 0) + 1
rep = {k: v for k, v in openers.items() if k not in ("the", "a", "an") and v > max(8, 0.08 * len(sents))}
if rep: issues.append(f"REPEATED OPENERS: {rep}")
for sec in ["## Results", "## Discussion"]:
    if sec in body:
        part = body.split(sec)[1].split("\n## ")[0]
        for p in [p for p in part.split("\n\n") if len(p.split()) > 40 and not p.startswith("#")]:
            if not re.search(r"\d|\(.*?\d{4}\)|Table|Figure", p): issues.append(f"NO NUMBER/CITATION in {sec[3:]} paragraph: '{p[:60]}...'")
hard = [i for i in issues if not i.startswith("INFO")]
print("\n".join(issues)); print("STYLE_LINT:", "PASS" if not hard else f"{len(hard)} issues"); sys.exit(1 if hard else 0)
