# Review R08 — Reproduction (clean-environment rebuild)

Procedure: cloned the repository fresh into an empty directory and followed the documented steps to run `python run_all.py --mode quick`.

## Findings (fixed this round)
- **R08-1 (MAJOR, fixed):** From a clean clone, `run_all.py` failed with `ModuleNotFoundError: No module named 'PRGminer'` — the released model (`external/PRGminer`) is gitignored and was only cloned as a side effect of `scripts/get_data_rprot.py`, which `run_all.py` did not call. There was also no README documenting the setup order. Fix: added `README.md` with the reproduction sequence (setup_env -> get_data_rprot -> run_all) and made `run_all.py` clone `external/PRGminer@15322bf` itself if missing.
- **R08-2 (MAJOR, fixed):** `run_all.py --mode quick` then failed with `FileNotFoundError: data/interim/v2_allvsall.blastp.tsv` — quick mode's `blast_nn` depended on the full all-vs-all BLAST table, which is gitignored and not rebuilt in quick mode, so quick mode was not self-contained. Fix: `src/rprot/quick.py` now builds a BLAST table over its own small subsample (makeblastdb + blastp), so quick mode runs from a clean clone with no `data/interim/` artifacts.

## Result after fixes
`run_all.py --mode quick` completes in ~12 s on 4 CPU from a clean clone, running every method (pfam_rule, length_lr, rf_aacdpc, svm_cksaap, esm8m_lr, blast_nn) plus the E3 smoke test, and reproduces the headline behaviour (released PRGminer calls 100% of the sampled developmental receptors R).

## Not tested here
- `--mode full` end-to-end (hours; the committed `results/runs_v2/` + E3 checkpoints let it resume rather than recompute). The data-download checksums in `scripts/get_data_rprot.py` were verified in earlier sessions.

Recommendation: Minor revision (reproduction now works; verify `--mode full` on the final version before submission).
