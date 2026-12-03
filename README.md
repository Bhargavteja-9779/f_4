# Homology- and domain-controlled re-evaluation of plant R-protein predictors

Code and data for the manuscript (see `manuscript/Final_Manuscript.docx`). The project is driven by `MASTER_PROMPT.md`; state lives in `STATE/`.

## Reproduce from a clean checkout

```bash
bash scripts/setup_env.sh                       # Python deps + ncbi-blast+, hmmer, mmseqs2
python scripts/get_data_rprot.py                # download inputs (UniProt, RefPlantNLR, PRGdb, Pfam), verify SHA-256, and clone external/PRGminer@15322bf
PYTHONPATH=src python run_all.py --mode quick    # minutes: every code path on a small subsample -> results/quick/
PYTHONPATH=src python run_all.py --mode full     # full benchmark, E1-E6, stats, tables, figures (resumes via DONE markers and E3 checkpoints)
```

Hardware used: 4 CPU cores, 15 GB RAM, no GPU. ESM2 weights download from Hugging Face (`us.aws.cdn.hf.co`); set `HF_HUB_DISABLE_XET=1` (already set in `src/rprot/features.py`). `data/processed/` (the frozen benchmark) and `results/runs_v2/` are committed, so `--mode full` resumes without re-downloading; `data/interim/` (BLAST all-vs-all, feature caches) and `external/` are regenerated.

## Layout
- `src/rprot/` — pipeline modules (E1-E6). `scripts/` — statistics, tables, figures, audits, manuscript render.
- `experiments/PREREGISTRATION.md` — hypotheses, splits, metrics and amendments A1-A10 (dated).
- `manuscript/` — source (`manuscript_src.md` with `{{...}}` placeholders filled by `scripts/render_manuscript.py` from `results/statistics_v2.json`), references, docx.
- `tables/`, `figures/`, `supplementary/` — generated outputs. `REVIEW/` — the adversarial review record.
