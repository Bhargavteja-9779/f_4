# Review R08 — reproducibility / reproduction (round 3, complete)

Reviewer: independent reproduction reviewer. Clean `git clone` of branch claude/inspiring-mendel-g323f2 at f974295 into a scratch
directory, later fast-forwarded to ea6fc9b (author commits db770e8/ea6fc9b landed during the review). Only README.md was followed.
Nothing was run with `--release`; no model was evaluated on the external set. The working repository was not modified except for
this file and issues_R08.csv.

## Environment
Python 3.13.18; scikit-learn 1.9.1, torch 2.15.0, transformers 5.24.1, numpy 2.5.3, scipy 1.18.1 (match requirements.txt).
blastp 2.12.0+, HMMER 3.4, MMseqs2 15-6f452 already on PATH, so `setup_env.sh` was not needed. Sandbox network blocks prgdb.org.

## Commands, timings, outcomes
| step | command | wall time | outcome |
|---|---|---|---|
| data | `python scripts/get_data_rprot.py` (run 1) | killed at 10 min | stuck in back-off on prgdb.org |
| data | `python scripts/get_data_rprot.py` (run 2) | 25 min 3 s | exit 1, see below |
| quick | `python run_all.py --mode quick` | 1 min 54 s | exit 0 (README: < 10 min, confirmed) |
| tests | `PYTHONPATH=src python -m pytest -q tests` | 86 s | `6 passed, 112 warnings` |
| BLAST | README one-liner `blast_prep.v2_allvsall()` | 10 min 41 s | exit 0, 65 MB table |
| sets | `PYTHONPATH=src python -m rprot.build_sets` (interim removed) | 4 min 34 s | exit 0; data/processed byte-identical; cluster partitions identical |
| regen | compute_statistics_v2 / secondary_v2 / compute_statistics_v2 | 128 s / 5 s / 131 s | exit 0 |
| regen | make_tables / make_figures | 2 s / 5 s | exit 0 (Matplotlib deprecation warning only) |
| regen | render_manuscript / check_numbers / style_lint | <1 s each | `290 placeholders; missing: []`, `CHECK_NUMBERS: PASS`, `STYLE_LINT: PASS` |
| regen | build_docx | 1 s | `docx written; main-text words: 9104` (9099 at f974295) |

Download output (verbatim, run 2): every UniProt/QuickGO/RefPlantNLR file `OK` (checksums match, including moving UniProt
sources); `retry prgdb/ReferenceResistanceGenes.fasta.gz <urlopen error Tunnel connection failed: 403 Forbidden (agent proxy: no
rule or network setting allows this host)>` x6 for each PRGdb file; `retry pfam/Pfam-A.hmm.gz [Errno 104] Connection reset by peer`
then `pfam/Pfam-A.hmm.gz 658.4 MB OK` (Range resume worked); final `HUMAN BLOCKER: not downloaded
['prgdb/ReferenceResistanceGenes.fasta.gz', 'prgdb/PRGdb5_ReferenceResistanceGenes.fasta.gz'] (PRGminer was still cloned)`.
No checksum mismatch. The PRGdb failure is the sandbox proxy, not the repository, but prgdb.org is a single non-archival source.

Spot reproduction (no permutations): E3 BLAST-NN observed AUROCs, seeds 0-2, cluster-disjoint 0.845/0.845/0.845 and random
0.857/0.770/0.802, identical to results/runs_v2/E3/blast_nn/results.json.

## git status after regeneration
- `results/statistics_v2.json`: 524-line diff, but a recursive comparison of old and new JSON found 0 differing values; the diff is
  only dictionary key order (non-deterministic). Not meaningful, but noisy.
- `results/quick/quick_results.json`: timing and quick-mode values (expected; quick output).
- `manuscript/Final_Manuscript.docx`: binary differs, every zip member identical (container metadata only).
- tables/, supplementary/, figures/, manuscript/manuscript.md: unchanged. data/processed unchanged after a from-scratch build_sets.
- At f974295 the committed PDF was stale (old title, 4,360 words, 6 figures, 5 tables) and the docx lacked Table 7; both fixed in
  ea6fc9b, but no README command builds the PDF.

## Status of R08-1 .. R08-5
- R08-1 fixed: Pfam-A downloaded with resume after a reset; PRGminer cloned even when other files fail.
- R08-2 fixed: README command builds the BLAST table (10.7 min).
- R08-3 mostly fixed: run_all full now calls A10, leakage_audit, timing; still omits get_data, build_sets/splits, build_docx, PDF (R08-15).
- R08-4 partly fixed: disclosed in Methods, but "folds differed slightly" is wrong: 0/100 permuted splits equal the observed one,
  42% of proteins change fold-mates on average (R08-10).
- R08-5 not fixed: README says RF and ESM2-150M/650M nulls are archived; only rf_aacdpc/results.json holds one (R08-9).

## New major findings
1. R08-6 (MAJOR) Code, benchmark lists, splits and per-run results are now "available on request" (manuscript.md:137) in a paper
   whose title offers a benchmark and whose Methods (:77) claim one-command reproduction; ":137 All data are public" contradicts it.
2. R08-7 (MAJOR) E3 tuning uses random inner folds under the cluster-disjoint protocol (src/rprot/e3v2.py:38) while Methods (:53)
   and the pre-registration say "same split type". Undisclosed deviation in the main test.
3. R08-8 (MAJOR) The title "not immune function" asserts a negative that the authors themselves call absence of evidence (:119);
   ESM2-35M is nominally significant (p 0.04; 0.013 without near-immune decoys); the null 95th percentile is not a minimum
   detectable effect (power ~50% there), so the 0.71 detection limit in the abstract is optimistic.
Moderate: R08-9..R08-13 (archived nulls, permutation wording, dropped v1 59% PRGdb result, abstract framing of by-design PRGminer
behaviour, unfrozen inputs). Minor: R08-14..R08-16.

## Scores (1-10)
Novelty 5; rigour 5; statistics 5; reproducibility 6 (computational chain reproduces exactly; availability "on request" and unfrozen
inputs pull it down); clarity 6; journal fit (Frontiers in Plant Science, Plant Bioinformatics) 6.

## Recommendation
Major revision. The committed results regenerate exactly and the data build is deterministic, which is good, but the paper cannot
be accepted while its benchmark and code are withheld, the headline E3 test deviates from its stated tuning protocol, and the
title states a negative conclusion the underpowered test cannot support.
