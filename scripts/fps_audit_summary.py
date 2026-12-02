#!/usr/bin/env python3
"""Summarise the full-text reading of the 16-article Frontiers in Plant Science reference set (Supplementary Table S4)
into results/audit/fps_audit.json. A row counts as a 'sequence classifier' if the article trains a classifier whose
inputs are biological sequences (DNA, RNA or protein) and evaluates it on held-out sequences; this flag is assigned per DOI
below from the article descriptions in the table (not from the outcome columns)."""
import json, os, pandas as pd
A = pd.read_csv("supplementary/tableS4_fps_predictor_audit.csv"); R = pd.read_csv("supplementary/tableS4_fps_reference_set.csv")
SEQ_CLASSIFIER = {"10.3389/fpls.2025.1411525", "10.3389/fpls.2025.1617495", "10.3389/fpls.2025.1629794", "10.3389/fpls.2025.1698951",
                  "10.3389/fpls.2025.1718258", "10.3389/fpls.2025.1618174", "10.3389/fpls.2025.1626539"}
s = A[A.doi.isin(SEQ_CLASSIFIER)]
yes = lambda c: c.fillna("").astype(str).str.strip().str.lower().str.startswith("y")
desc_neg = s[~s.hard_negatives.fillna("NA").astype(str).str.upper().str.startswith(("NA", "NAN"))]
yr = pd.to_datetime(R.published, format="%d %B %Y").dt.year
out = dict(n_articles=int(len(A)), n_sequence_classifiers=int(len(s)), n_seqclf_identity_split=int(yes(s.homology_controlled_split).sum()),
           n_seqclf_described_negatives=int(len(desc_neg)), n_seqclf_matched_negatives=int(yes(desc_neg.hard_negatives).sum()),
           year_range=[int(yr.min()), int(yr.max())], n_r_gene_articles=int(A.title.str.contains("R-gene|NLR|resistance gene", case=False, regex=True).sum()))
os.makedirs("results/audit", exist_ok=True); json.dump(out, open("results/audit/fps_audit.json", "w"), indent=1); print(out)
