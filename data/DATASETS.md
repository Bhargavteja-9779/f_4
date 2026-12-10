# Datasets (R-protein study)
| dataset | source / version | licence | size used | role | known issues |
|---|---|---|---|---|---|
| UniProtKB/Swiss-Prot Viridiplantae | rest.uniprot.org, release 2026_04 (4 Nov 2026), downloaded 2026-11-29 | CC BY 4.0 | 42,110 entries -> v2 benchmark: P_imm_exp 64 (+ RefPlantNLR 407 = 471 immune positives), N_dev 69, D_dual 17, N_gen 9,567 | positives (immune receptors with experimental GO), domain-matched negatives, generic negatives | GO experimental annotations are Arabidopsis-heavy (TAIR); absence of a defense annotation is not proof of no immune role |
| QuickGO experimental annotations | EBI QuickGO API, immune term GO:0006952 (defence response; amendment A1 broadened it from GO:0098542) and developmental term GO:0032502, ECO:0000269 + descendants, 2026-11-29 | CC BY 4.0 | defence 1,274 / development 3,745 proteins | label definitions | amendment A1: NOT-qualified annotations and expression-only (IEP) evidence are excluded; receptors with both immune and developmental evidence form the separate D_dual class (17) |
| RefPlantNLR v20200528 | Zenodo 10.5281/zenodo.3936022 (Kourelis et al. 2021) | CC BY 4.0 | 415 NLRs (347 after duplicate removal) | validated immune positives | NLR only; Solanaceae/Poaceae-rich |
| PRGdb 4.0 / 5.0 reference R genes | prgdb.org (Calle Garcia et al. 2022; Dublino et al. 2026), 2026-11-29/30 | academic database; reuse terms not explicitly stated on site (HUMAN TO CONFIRM before submission) | v5 462 refs -> 311 new vs v4 -> 23 at <40% id (primary), 85 at <90% | external positives (single logged access) | mixed classes; no developmental receptors |
| Pfam 39.0 | EBI FTP | CC0 | 23 receptor-relevant HMMs | architecture annotation (hmmsearch --cut_ga) | — |
| Arabidopsis proteome UP000006548 | UniProt 2026_04 | CC BY 4.0 | longest isoform per gene | proteome-scale analysis (release only) | gene-name parsing for isoform collapse |
| PRGminer v0.2.0 models | github.com/usubioinfo/PRGminer @15322bf | GPL-3.0 | 2 TFLite models | audited tool | training data not released |
Prior benchmark protocol: PRGminer random 9:1 split and 10-fold CV; prPred / PEC-stacking random CV + independent set; PlantDRPpred validation at <=40% identity.
Class distribution and lengths: data/LEAKAGE_AUDIT.md; data/processed/rprot_summary.json.
