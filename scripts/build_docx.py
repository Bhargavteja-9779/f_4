#!/usr/bin/env python3
"""manuscript/manuscript.md -> manuscript/Final_Manuscript.docx (Frontiers layout: title page, abstract, keywords, sections,
statements, references, figure legends with embedded figures, editable tables)."""
import re, glob, pandas as pd
from docx import Document
from docx.shared import Pt, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH
md = open("manuscript/manuscript.md").read()
doc = Document(); st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
for s in doc.sections: s.left_margin = s.right_margin = Mm(25)
def add_runs(p, text):
    for tok in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|\^[^^]+\^)", text):
        if not tok: continue
        if tok.startswith("**"): r = p.add_run(tok[2:-2]); r.bold = True
        elif tok.startswith("^"): r = p.add_run(tok[1:-1]); r.font.superscript = True
        elif tok.startswith("*"): r = p.add_run(tok[1:-1]); r.italic = True
        else: p.add_run(tok)
body_words = len(re.sub(r"## (Abstract|References|Figure legends|Tables|Data Availability Statement).*?(?=\n## |\Z)", "", md.split("## Introduction", 1)[1].split("## Data Availability Statement")[0], flags=re.S).split())
_abs_m = re.search(r"## Abstract\s*(.*?)(?=\n## )", md, flags=re.S); abstract_words = len(_abs_m.group(1).split()) if _abs_m else 0
FIG = {f"Figure {i}": f for i, f in enumerate(sorted(glob.glob("figures/fig*_*.png")), 1)}
TAB = {"Table 1": "tables/table1_benchmark.csv", "Table 2": "tables/table2_prgminer.csv", "Table 3": "tables/table3_e2.csv", "Table 4": "tables/table4_e3.csv", "Table 5": "tables/table5_release.csv"}
lines = md.split("\n"); i = 0; section = ""
for ln in lines:
    if ln.startswith("# "):
        h = doc.add_heading(ln[2:], level=0)
        doc.add_paragraph(f"Frontiers in Plant Science, Plant Bioinformatics (Original Research). Word count (main text): {body_words:,}; Abstract: {abstract_words}; Figures: {len(FIG)}; Tables: {len(TAB)}")
        continue
    if ln.startswith("## "): section = ln[3:]; doc.add_heading(section, level=1); continue
    if ln.startswith("### "): doc.add_heading(ln[4:], level=2); continue
    if not ln.strip(): continue
    p = doc.add_paragraph(); add_runs(p, ln)
    m = re.match(r"\*\*(Figure \d+)\.\*\*", ln)
    if m and m.group(1) in FIG and section == "Figure legends":
        doc.add_picture(FIG[m.group(1)], width=Mm(160)); doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    m = re.match(r"\*\*(Table \d+)\.\*\*", ln)
    if m and m.group(1) in TAB and section == "Tables":
        df = pd.read_csv(TAB[m.group(1)]).astype(str)
        t = doc.add_table(rows=1, cols=len(df.columns)); t.style = "Table Grid"
        for j, c in enumerate(df.columns): t.rows[0].cells[j].text = str(c)
        for _, r in df.iterrows():
            cells = t.add_row().cells
            for j, c in enumerate(df.columns): cells[j].text = str(r[c])
        for row in t.rows:
            for c in row.cells:
                for pp in c.paragraphs:
                    for rr in pp.runs: rr.font.size = Pt(8)
cp = doc.core_properties
cp.author = "Bhargav Teja P N; Rajay Vedaraj I S"
cp.last_modified_by = "Bhargav Teja P N; Rajay Vedaraj I S"
cp.title = "Resistance-protein predictors flag receptor architecture, not immune function"
cp.comments = ""
doc.save("manuscript/Final_Manuscript.docx"); print("docx written; main-text words:", body_words)
