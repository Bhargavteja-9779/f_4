#!/usr/bin/env python3
"""Assemble the cited supplementary tables (S1-S8) into manuscript/Supplementary_Material.docx."""
import os, pandas as pd
from docx import Document
from docx.shared import Pt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = {
 "S1": ("Audit of recent Frontiers in Plant Science machine-learning articles: per-article coding of split design and negative selection (predictor audit), and the reference set.",
        ["tableS1_fps_predictor_audit.csv", "tableS1_fps_reference_set.csv"]),
 "S2": ("First-version locked-test E3 AUROCs (reported as history): immune vs developmental LRR receptors on the earlier locked partition.", ["tableS2_e3_locked.csv"]),
 "S3": ("Hyperparameter grids searched by nested inner cross-validation for each tuned method.", ["tableS3_grids.csv"]),
 "S4": ("Cluster-bootstrap 95% intervals for the tier AUROCs (2,000 resamples of 30%-identity clusters).", ["tableS4_bootstrap.csv"]),
 "S5": ("Secondary pre-registered outcomes: sensitivity, specificity, Matthews correlation, Brier score and expected calibration error; Newcombe intervals and identity-threshold sensitivity.",
        ["tableS5_secondary.csv", "tableS5_secondary_other.csv"]),
 "S6": ("Immune vs developmental LRR receptors refitted without the largest 30%-identity cluster (sensitivity analysis S-A8), by method and protocol.", ["tableS6_e3_without_dominant_cluster.csv"]),
 "S7": ("Within-architecture descriptive checks (subclass rule, BLAST with close hits masked, per-fold composition) and the composition of the dominant receptor cluster.",
        ["tableS7_e3_descriptives.csv", "tableS7_e3_dominant_cluster.csv"]),
 "S8": ("Running cost: cross-validation wall time and parameter count per method, and released-PRGminer time per proteome (4 CPU cores, no GPU).", ["tableS8_running_cost.csv"]),
}
doc = Document()
doc.add_heading("Supplementary Material", level=0)
doc.add_paragraph("Can AI find a crop's disease-resistance genes? A reality check shows popular predictors recognise protein architecture, not immune function. P N Bhargav Teja and Ragavan K.")
for num, (legend, files) in S.items():
    doc.add_heading(f"Supplementary Table {num}", level=1)
    doc.add_paragraph(legend)
    for fn in files:
        p = os.path.join(ROOT, "supplementary", fn)
        if not os.path.exists(p): doc.add_paragraph(f"[missing: {fn}]"); continue
        df = pd.read_csv(p)
        if len(files) > 1: doc.add_paragraph(fn, style="Intense Quote")
        t = doc.add_table(rows=1, cols=len(df.columns)); t.style = "Light Grid Accent 1"
        for j, c in enumerate(df.columns): t.rows[0].cells[j].text = str(c)
        for _, r in df.iterrows():
            cells = t.add_row().cells
            for j, c in enumerate(df.columns): cells[j].text = str(r[c])
        for cell in t.rows[0].cells:
            for pa in cell.paragraphs:
                for run in pa.runs: run.font.bold = True; run.font.size = Pt(8)
out = os.path.join(ROOT, "manuscript", "Supplementary_Material.docx"); doc.save(out); print("wrote", out)
