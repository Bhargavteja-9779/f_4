#!/bin/bash
# Runs D.3 sampling for all candidates (journal-wide, published 2026-05-29..2026-11-29, target 60 OR articles)
cd "$(dirname "$0")/.."
tail -n +2 journal_selection/candidates.tsv | while IFS=$'\t' read slug name issn; do
  [ -f journal_selection/timeline_samples/$slug.csv ] && continue
  python3 scripts/sample_timelines.py "$slug" "$issn" 2026-05-29 2026-11-29 60 || echo "FAIL $slug"; sleep 2
done
