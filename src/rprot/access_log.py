"""Append-only log of every evaluation that touches locked-test or external rows (F.2b)."""
import os, csv, datetime, subprocess
from rprot import sets
def log_access(what, reason):
    p = os.path.join(sets.ROOT, "results", "test_access_log.csv"); new = not os.path.exists(p)
    commit = subprocess.run(["git", "-C", sets.ROOT, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    with open(p, "a", newline="") as f:
        w = csv.writer(f)
        if new: w.writerow(["timestamp_utc", "commit", "what", "reason"])
        w.writerow([datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), commit, what, reason])
