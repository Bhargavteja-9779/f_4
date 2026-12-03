# Re-evaluating plant disease-resistance (R) protein predictors under homology and domain control

Code, data provenance and results for the manuscript in `manuscript/` (target: *Frontiers in Plant Science*, Plant Breeding).
The study asks whether sequence classifiers of plant R proteins recognise immune function or only shared domain
architecture and homology. It audits the released PRGminer model, retrains published-style predictors (composition random
forest, CKSAAP SVM), simple baselines (Pfam architecture rule, length, BLAST nearest neighbour) and frozen ESM2 embeddings
under identity-clustered splits, and tests them on immune versus developmental receptors of the same architecture.

## Requirements
- Linux (tested on Ubuntu/Debian), Python 3.13, 4 CPU cores, no GPU needed, ~10 GB free disk.
- Command-line tools: `mmseqs2`, `hmmer`, `ncbi-blast+`.
- Network access to rest.uniprot.org, www.ebi.ac.uk / ftp.ebi.ac.uk, zenodo.org, prgdb.org, github.com and huggingface.co
  (only for re-downloading data and ESM2 weights).

## Setup
```bash
bash scripts/setup_env.sh                       # apt tools + pinned Python packages (requirements.txt, CPU torch)
python scripts/get_data_rprot.py                # downloads every dataset, checks SHA-256 (data/checksums_rprot.sha256), clones PRGminer @15322bf into external/
PYTHONPATH=src python -m rprot.build_sets       # deterministic; outputs already committed in data/processed/
```
Without root, install the three command-line tools another way and run `pip install -r requirements.txt`.

The BLAST all-vs-all table `data/interim/v2_allvsall.blastp.tsv` (input to the BLAST nearest-neighbour method, `e3_extra.py`,
`a10_contamination.py` and `leakage_audit.py`) is not committed (size). `--mode full` builds it first; to build it on its own (~15 min):
```bash
PYTHONPATH=src python -c "from rprot import blast_prep; blast_prep.v2_allvsall()"
```

E3 permutation nulls: one random-number stream (seed 20261129) is drawn sequentially across the methods run in a process, so a
method re-run on its own draws a different null realisation (p-values then agree within Monte Carlo error, not exactly).
Runs started after checkpointing was added (random forest, ESM2-150M/650M) store the exact generator state and resume to
identical numbers; their full null vectors are archived in `results{,_dropdom}.json` (`scripts/archive_e3_nulls.py`, which also
re-derives the committed summaries). Earlier runs kept only null summaries (mean, 5th/95th percentile, p).

## Run
```bash
python run_all.py --mode quick                  # every code path on a small subsample, < 10 min on 4 CPU -> results/quick/
python run_all.py --mode full                   # all experiments (E1-E6, sensitivity runs, audits), statistics, tables, figures, manuscript
PYTHONPATH=src python -m pytest -q tests        # unit tests
```
`--mode full` takes many CPU hours (the random-forest permutation null in E3 alone is several hours); it resumes from
`DONE` markers, `results.json` files and permutation checkpoints, so it can be interrupted and restarted.
The single logged evaluation on the external set is run only with `--release --reason "<why>"` (see `results/test_access_log.csv`).

Regenerating outputs from the committed results (minutes):
```bash
python scripts/compute_statistics_v2.py && python scripts/secondary_v2.py && python scripts/compute_statistics_v2.py
python scripts/make_tables.py && python scripts/make_figures.py
python scripts/render_manuscript.py && python scripts/check_numbers.py && python scripts/style_lint.py
python scripts/build_docx.py
```
Every number in the manuscript is a `{{placeholder}}` in `manuscript/manuscript_src.md`, filled from
`results/statistics_v2.json` by `render_manuscript.py`; `check_numbers.py` fails if a typed number cannot be traced.

## Layout
| path | contents |
|---|---|
| `src/rprot/` | data sets, features, models, experiments (`e1e4v2`, `e2v2`, `e3v2`, `e5`, `e6`), quick mode |
| `scripts/` | data download, audits, statistics, tables, figures, manuscript rendering |
| `experiments/PREREGISTRATION.md` | pre-registered plan and dated amendments A1-A10 |
| `data/` | `DATASETS.md` (sources, versions, licences), `LEAKAGE_AUDIT.md`, processed sets and splits |
| `results/` | per-run outputs (`runs_v2/`), audits, `statistics_v2.json` |
| `tables/`, `figures/`, `supplementary/` | generated tables, figures (PNG/TIFF) and Supplementary Tables S1-S8 |
| `manuscript/` | source with placeholders, rendered Markdown, Word/PDF |
| `REVIEW/`, `STATE/` | internal review rounds and project log |

## Data and licences
Code: MIT (`LICENSE`). Data sources and their licences are listed in `data/DATASETS.md`. PRGdb sequences are not
redistributed (no reuse terms found); `get_data_rprot.py` downloads them. PRGminer (GPL-3.0) is cloned, not vendored.

## Citation
See `CITATION.cff`.
