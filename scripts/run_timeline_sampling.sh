#!/bin/bash
# D.3 sampling for candidates that pass hard filter 1 (JIF rank quartile Q1 per Frontiers 2026 table);
# journal-wide, published 2026-05-29..2026-11-29, target 60 Original Research articles each.
cd "$(dirname "$0")/.."
python3 - <<'PY' > /tmp/q1_candidates.tsv
import csv
j={r['journal']:r for r in csv.DictReader(open('journal_selection/frontiers_jif2025_table.csv'))}
for l in open('journal_selection/candidates.tsv').read().strip().split('\n')[1:]:
    s,n,i=l.split('\t')
    if j.get(n,{}).get('JIF_rank_quartile')=='Q1': print(l)
PY
while IFS=$'\t' read slug name issn; do
  [ -f journal_selection/timeline_samples/$slug.csv ] && continue
  pgrep -f "sample_timelines.py $slug " >/dev/null && continue
  python3 scripts/sample_timelines.py "$slug" "$issn" 2026-05-29 2026-11-29 60 || echo "FAIL $slug"; sleep 2
done < /tmp/q1_candidates.tsv
