# Review R12 — Integrity and leakage audit (round 12)

Reviewer role: R12, integrity and leakage auditor. Any genuine integrity violation
(fabrication, backdated pre-registration, undisclosed test-set access, numbers that
do not trace, concealed unfavourable results) is treated as FATAL. Default stance:
reject unless the evidence clears it.

## Bottom line

On the integrity axis the manuscript is clean. I found **no FATAL violation**:
numbers trace to `results/statistics_v2.json`, the ten DOIs I re-queried all resolve
on Crossref with matching titles, the pre-registration amendments are committed before
the results they govern, seeds are fixed and deterministic, the generative-AI
disclosure is present in both Methods and Acknowledgements with model identifiers, the
PRGminer GPL-3 model is not redistributed, and the cross-fold homology residual is
reported honestly. The required unfavourable results (BLAST 0% on the external set; the
learned-method E3 permutation nulls that are not exceeded) are present in Tables 4 and 5.

The one substantive problem is a **prose misstatement that contradicts the authors' own
Table 5** (External set section): the sentence "every retrained method called a majority
R" is false — BLAST scores 0.0 and Length-only 0.304. Because the true numbers are
nonetheless printed in Table 5 and named in the release commit log, this is overclaiming,
not concealment, so I rate it MAJOR rather than FATAL; it must be corrected, and the
Discussion should confront that BLAST — the method the paper elevates as the one useful
signal — recovers 0% of genuinely novel (<40% identity) R genes.

## Integrity checklist (what I verified)

1. **Test-access log vs claimed accesses — PASS.**
   `results/test_access_log.csv` has three data rows: two v1-release rows at
   2026-11-30T03:58:00 (commit 30f680a; E1 PRGminer + E2 methods on the v1 locked test,
   PRGdb external, Arabidopsis proteome) and one v2-external row at 2026-11-30T11:32:20
   (commit 74b7f3a). `statistics_v2.json["n_test_access"] = 3` matches. The manuscript's
   claim that the external set was "evaluated once, by a single logged access after all
   development runs had finished" is honest: the single v2 external access (11:32:20)
   follows the "all v2 development runs complete" commit (74b7f3a, 11:32:11) and precedes
   `release_v2` (3130aa7, 11:36:56). The v1 locked-test rows are correctly described as v1
   history (Amendment A2).

2. **Pre-registration amendments A1–A5 dated before the results they affect — PASS.**
   `git log -- experiments/PREREGISTRATION.md`:
   - A1 412d51d 04:48:42, A2 d9db3f5 04:53:40, A3 c33006d 04:55:28 — all before the first
     v2 run (`results/runs_v2` earliest: d9bf3af 08:39:06; E1/E4 431f44d 08:40:37). A1–A3
     govern labels, splits, tuning grid and dropping the DPC-CNN — all pre-run. Consistent.
   - A4 a57f69f 09:43:05 ("release_v2.py (not yet run)") precedes the external evaluation
     (`release_v2` 3130aa7, 11:36:56). Consistent.
   - A5 c8c26c4 09:53:41 is a mid-campaign compute amendment (SVM trains on a 2,000-generic
     subsample; E3 permutations cut 500→200). It is dated before the specific runs it
     governs: `statistics_v2.json` shows svm/blast/rf E3 at `n_perm` 200 while esm35m and
     length (scored earlier) retain 500 — the exact ordering A5 claims. The changes are
     benign (the SVM is the weakest method, so a reduced-sample disadvantage cannot flatter
     it; blast's null q95 0.736 is far below its observed 0.845, so 200 vs 500 permutations
     does not move significance). No sign of a result-driven choice. See MODERATE issue on
     disclosure of its mid-run timing and a stale code docstring.

3. **Seeds fixed/deterministic — PASS.** `SEED = 20261129` (`src/rprot/build_sets.py`,
   `sets.py`); `np.random.default_rng(SEED)` for sampling; `random_state=seed` in
   `StratifiedKFold`/`StratifiedGroupKFold`; outer seeds `range(10)`; inner tuning
   `seed+1000`; permutation nulls seeded. No uncontrolled randomness found.

4. **Every manuscript number traces to results — PASS (with a caveat on the gate).**
   `python scripts/check_numbers.py` → `CHECK_NUMBERS: PASS` (37 typed numbers, none
   untraceable). I additionally hand-checked ~25 headline numbers against
   `statistics_v2.json` (N_dev 68/69 = 0.986, CI 0.922–0.997; N_gen 0.044; E4 705/729,
   1,855 calls, 476 kinases, 674/36%; pfam 0.994, length 0.953; E3 blast 0.845 /
   p_holm 0.030, esm35m 0.779/0.240, esm8m 0.716/0.583, rf 0.666, length 0.318; external
   PRGminer 18/23). All match. The manuscript body is `{{placeholder}}`-bound to the
   results file, which is strong provenance. Caveat (see MODERATE): `check_numbers.py`
   only matches digit tokens as context-free substrings against a pooled results corpus,
   runs on the templated source, and therefore cannot catch a misstated *verbal*
   quantitative claim — exactly the failure mode of the Table-5 sentence below.

5. **Citations resolve — PASS.** I re-queried 10 DOIs against Crossref live:
   10.3389/fpls.2025.1411525 (PRGminer), 10.1093/nar/gkag1217 (PRGdb 5.0),
   10.64898/2026.10.21.760626 (DREM preprint), 10.64898/2026.11.04.764373 (Protify),
   10.1093/plphys/kiag276, 10.1371/journal.pbio.3001124, 10.1126/science.ade2574,
   10.1038/s41477-025-02110-w, 10.1093/nar/gkae997, 10.1016/j.patter.2023.100804 — all
   returned status ok with matching titles, including the unusual preprint prefixes.
   `manuscript/references/verification.csv` marks all 57 entries VERIFIED via Crossref/
   DataCite.

6. **Generative-AI disclosure — PASS (compliant).** Methods: "Generative AI (Claude,
   Anthropic, accessed through Claude Code; see the Acknowledgments for versions)".
   Acknowledgments: "Claude (Anthropic) … Opus-family models, identifiers claude-opus-5-5
   and claude-opus-4-8 as served during November 2026; https://www.anthropic.com". Journal
   policy (`author_guidelines.md` line 26) requires acknowledgement in Acknowledgements and
   Methods, listing name, version, model and source — satisfied in both sections.

7. **Data licences — mostly PASS, one open item.** PRGminer v0.2.0 GPL-3.0 stated and
   "not redistributed" (Data Availability; `DATASETS.md`). RefPlantNLR CC BY 4.0, UniProt/
   QuickGO CC BY 4.0, Pfam CC0 — stated. **Gap:** PRGdb terms are not stated in the
   manuscript, and `DATASETS.md` itself flags PRGdb 4.0 as "academic database; licence not
   stated (human to confirm)". The repository redistributes benchmark sequence lists
   including the PRGdb 5.0-derived external positives. See MODERATE issue.

8. **No selective reporting / v1→v2 concealment — PASS.** BLAST 0% external is in Table 5
   (0.0, 23, CI 0.000–0.143) and the `release_v2` commit message. The learned-method E3
   nulls that are not exceeded are in Table 4 (esm35m p_holm 0.24, esm8m 0.58, rf 0.58).
   The honest "undecided whether a learned signal beyond homology exists" framing is kept
   in Abstract, Results, Discussion and Conclusion. The v1→v2 reframing (drop locked test,
   cluster-disjoint CV on all labelled data, separate D_dual class, within-LRR permutation
   test) is each dated and justified (A1–A3, forced by the re-clustering collision in A2),
   not a vehicle for hiding an unfavourable result. The sharp unfavourable results survive
   into v2 tables.

9. **Cross-fold homology residual reported honestly — PASS.** `data/LEAKAGE_AUDIT.md`
   reports frac_pos_cross_fold ≥30% = 1.0 and ≥50% = 0.55 (pos) / 0.478 (dev). Methods
   (para "Identity clusters…") states "every positive still has some cross-fold training
   hit at 30% local identity and about half at 50%," and Discussion limitation 6 restates
   that the 30% cluster-disjoint protocol does not fully remove homology and that the BLAST
   result is therefore an upper bound. This is the correct, non-flattering reading.

## Issues

### MAJOR

**R12-1 — "every retrained method called a majority R" contradicts Table 5 (overclaim
that softens the external-set result).** External set section (Results): "…every
retrained method called a majority R at the threshold giving 95% specificity on held-out
generic proteins (Table 5)…". Table 5 and `statistics_v2.json["external"]` show BLAST
nearest-neighbour sensitivity 0.0 and Length-only 0.304 on the <40%-identity external set
— neither is a majority. The statement is false for two of the six methods. The data are
disclosed in Table 5, so this is overclaiming, not fabrication, hence MAJOR not FATAL. It
matters because the whole v2 narrative elevates homology/BLAST as "the only signal that
separates immune from developmental receptors" and "the basis of current discovery," yet
BLAST recovers **0%** of genuinely novel R genes — the clearest demonstration in the paper
that homology transfer does not generalise to the discovery use-case — and neither the
sentence nor the Discussion confronts it. Fix: correct the sentence to state that the
composition and language-model learned methods (and PRGminer) call a majority R while
BLAST (0%) and length (30%) do not, and add 1–2 sentences to the Discussion noting that
BLAST's 0% external sensitivity shows homology transfer fails on low-identity novel R
genes, which tempers the "homology is the one useful signal" claim (it discriminates
immune-vs-developmental among known relatives but does not retrieve novel positives).
needs_experiment: n.

### MODERATE

**R12-2 — PRGdb data licence/terms not stated in the manuscript; redistribution not
cleared.** Data Availability lists PRGdb 4.0/5.0 (prgdb.org) as sources but states no
licence; `DATASETS.md` marks it "licence not stated (human to confirm)". The repo
redistributes benchmark/external sequence lists derived from PRGdb. Matters for
compliance and for the paper's own "all data are public" claim. Fix: state PRGdb's terms
of use explicitly and confirm that the redistributed artefacts (IDs/lists, and sequences
if any) are permitted; if not, redistribute accession lists only and point to prgdb.org,
mirroring the PRGminer "not redistributed" treatment. needs_experiment: n.

**R12-3 — The "every number is script-verified" assurance is weaker than stated, and the
gate let R12-1 through.** Methods and Acknowledgements both assert every number is read by
a script from a committed results file. True for `{{placeholder}}`-bound digits, but
`scripts/check_numbers.py` matches digit tokens as context-free substrings against a
pooled corpus (a number passes if it appears anywhere in any results file, in any role),
runs on the templated source, and cannot see verbal quantitative claims — which is exactly
why the false "majority" claim (R12-1) passed with `CHECK_NUMBERS: PASS`. Matters because
the assurance invites over-trust. Fix: soften the wording to "every reported numeric value
is placeholder-bound to the results file" and/or strengthen the check to verify each
number against its specific source key and to flag unbound quantitative words. Low effort.
needs_experiment: n.

**R12-4 — Amendment A5 is a mid-run-campaign compute amendment; disclosure is adequate but
one code artefact is stale.** A5 (09:53:41) was committed after the v2 run campaign had
begun (08:39) and after esm35m/length E3 had already been scored at 500 permutations. The
ordering is internally consistent and the changes are benign (documented above), but
`src/rprot/e3v2.py` still says "500 permutations, seed 0" in its docstring while
svm/blast/rf actually ran 200 per A5, which could confuse a replicator. Matters for
reproducibility transparency. Fix: in the Revisions paragraph, note that A5 was introduced
during the run campaign and applied only to methods not yet scored; update the e3v2.py
docstring to reflect the 200/500 split. needs_experiment: n.

### MINOR

**R12-5 — Rounding inconsistency for the N_dev call rate.** Results renders 68/69 as "99%"
(`pct0`) while the Abstract renders it "98.6%" (`pct1`); both are machine-rendered but read
inconsistently. Fix: use one precision (98.6%) for this headline figure. needs_experiment: n.

**R12-6 — E3 permutation p-values are computed on seed 0 only while the reported AUROC is a
ten-seed mean.** `p_perm_seed0` tests seed-0's observed AUROC against a seed-0 null, but the
headline AUROC (e.g. BLAST 0.845) is the ten-seed mean; the significance claim and the
reported point estimate are not on identical quantities. Benign for BLAST (seed spread
tiny) but worth a half-sentence. Fix: state that the permutation p-value is seed-0-based,
or average it across seeds. needs_experiment: n.

**R12-7 — `DATASETS.md` carries stale v1 counts (N_dev 68, P_imm_exp 54) superseded by v2
(N_dev 69, P 471).** Not in the manuscript, but a reader cross-checking the repo will hit
the mismatch. Fix: update `DATASETS.md` to v2 counts or label the column "v1". needs_experiment: n.

## Why fewer than five MAJOR+MODERATE

My remit is narrow — integrity and leakage only — and on that axis this manuscript is
unusually clean: numbers are placeholder-bound and trace, citations resolve, the
pre-registration amendments are committed ahead of the runs they govern, seeds are
deterministic, the AI and licence disclosures are present, and the leakage residual is
reported against the authors' own interest. The genuinely substantive integrity-adjacent
problems reduce to one overclaim that misdescribes Table 5 (R12-1) and one unresolved
licence item (R12-2); the remaining items are process/transparency refinements. I did not
manufacture additional MAJOR/MODERATE findings to reach a quota. Scientific-merit
concerns outside my remit (small label set, confounded P-vs-N_dev contrast, BLAST's poor
discovery utility) are for the methodology reviewers; I flag only the parts that bear on
honesty of reporting.

## Scores (1–10)

- Novelty: 6 — a careful benchmark/negative-result re-evaluation; valuable but genre-incremental.
- Rigour: 7 — strong, honestly-bounded leakage control; docked for the external-set overclaim.
- Statistics: 7 — permutation nulls, cluster bootstrap, Holm correction; seed-0 p-value quirk.
- Reproducibility: 8 — placeholder-bound numbers, logged access, deterministic seeds, run trail; docked for the weak number-gate and stale artefacts.
- Clarity: 7 — generally precise; the "majority R" sentence is the notable slip.
- Journal fit: 7 — fits Frontiers in Plant Science original-research scope and AI policy.

## Recommendation

**Minor revision** (from the integrity standpoint; no fatal flaw found). Gating
conditions: (1) correct the false "every retrained method called a majority R" sentence
and add the BLAST-0%-external caveat to the Discussion (R12-1); (2) state and clear the
PRGdb licence/redistribution terms (R12-2). The remaining items are low-effort textual or
repository fixes.
