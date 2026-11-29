# Datasets (R-protein study)
| dataset | source / version | licence | size used | role | known issues |
|---|---|---|---|---|---|
| UniProtKB/Swiss-Prot Viridiplantae | rest.uniprot.org, release 2026_04 (4 Nov 2026), downloaded 2026-11-29 | CC BY 4.0 | 42,110 entries -> P_imm_exp 54, N_dev 68, N_gen 10,000 sample | positives (immune receptors with experimental GO), domain-matched negatives, generic negatives | GO experimental annotations are Arabidopsis-heavy (TAIR); absence of a defense annotation is not proof of no immune role |
| QuickGO experimental annotations | EBI QuickGO API, GO:0098542 / GO:0006952 / GO:0032502, ECO:0000269 + descendants, 2026-11-29 | CC BY 4.0 | 369 / 1,274 / 3,745 proteins | label definitions | IEP included under ECO:0000269 descendants for development terms |
| RefPlantNLR v20200528 | Zenodo 10.5281/zenodo.3936022 (Kourelis et al. 2021) | CC BY 4.0 | 415 NLRs (347 after duplicate removal) | validated immune positives | NLR only; Solanaceae/Poaceae-rich |
| PRGdb 4.0 reference R genes | prgdb.org/prgdb4 (Calle Garcia et al. 2022), 2026-11-29 | academic database; licence not stated (human to confirm) | 152 -> 64 with <90% identity to benchmark | external positives (release only) | mixed classes |
| Pfam 39.0 | EBI FTP | CC0 | 23 receptor-relevant HMMs | architecture annotation (hmmsearch --cut_ga) | — |
| Arabidopsis proteome UP000006548 | UniProt 2026_04 | CC BY 4.0 | longest isoform per gene | proteome-scale analysis (release only) | gene-name parsing for isoform collapse |
| PRGminer v0.2.0 models | github.com/usubioinfo/PRGminer @15322bf | GPL-3.0 | 2 TFLite models | audited tool | training data not released |
Prior benchmark protocol: PRGminer random 9:1 split and 10-fold CV; prPred / PEC-stacking random CV + independent set; PlantDRPpred validation at <=40% identity.
Class distribution and lengths: data/LEAKAGE_AUDIT.md; data/processed/rprot_summary.json.
