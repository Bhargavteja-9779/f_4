#!/usr/bin/env python3
"""Check that every step marked complete in STATE/state.json has its expected outputs."""
import json, sys, glob
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "C.1": ["MASTER_PROMPT.md", "CLAUDE.md", "STATE/state.json", "STATE/HANDOFF.md", "STATE/LOG.md", "STATE/project.json"],
    "D.1-D.5": ["journal_selection/journal_comparison.md", "journal_selection/journal_verification.md",
                "journal_selection/selected_journal.md", "journal_selection/timeline_samples/*.csv"],
    "D.6": ["journal_selection/author_guidelines.md"],
    "E.1": ["literature/search_log.csv"],
    "E.2-E.3": ["literature/candidates.md", "STATE/siblings.md"],
    "E.4": ["literature/matrix.csv"],
    "E.5": ["literature/novelty_map.md"],
    "E.6a": ["benchmark/reference_set.csv", "benchmark/rubric_scores.csv", "benchmark/our_scores.csv", "benchmark/benchmark_report_v*.md"],
    "F.2": ["experiments/PREREGISTRATION.md"],
    "F.3": ["data/DATASETS.md"],
    "F.4": ["data/LEAKAGE_AUDIT.md"],
    "G.1": ["run_all.py", "requirements.txt", "scripts/setup_env.sh", "scripts/get_data.py"],
    "G.exp": ["results/raw_results.csv", "results/statistics.json"],
    "G.E3-rf": ["results/runs_v2/E3/rf_aacdpc/results.json", "results/runs_v2/E3/rf_aacdpc/results_dropdom.json"],
    "G.v2": ["results/statistics_v2.json", "results/runs_v2/E1/predictions_benchmark_v2.csv.gz", "results/runs_v2/E4/arabidopsis_v2.csv.gz"],
    "H": ["figures/*", "tables/*"],
    "K.3": ["manuscript/Final_Manuscript.docx"],
}
def main():
    st = json.loads((ROOT / "STATE/state.json").read_text())
    bad = 0
    for step in st.get("completed_steps", []):
        for pat in EXPECTED.get(step, []):
            if not glob.glob(str(ROOT / pat)):
                print(f"MISMATCH: step {step} marked complete but missing {pat}"); bad += 1
    print("verify_state: OK" if bad == 0 else f"verify_state: {bad} mismatches")
    return 1 if bad else 0
if __name__ == "__main__":
    sys.exit(main())
