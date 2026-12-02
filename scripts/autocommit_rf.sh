cd /home/user/f_4
while pgrep -f "rprot.e3v2 rf_aacdpc" >/dev/null; do
  sleep 900
  if [ -n "$(git status --porcelain results/runs_v2/E3/rf_aacdpc)" ]; then
    for i in 1 2 3 4; do
      git add results/runs_v2/E3/rf_aacdpc && git commit -qm "[G.E3] rf_aacdpc checkpoint (auto) $(date -u +%H:%MZ) | next: continue rf E3

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01CVvjt4wLwUSnFCL7VJnjYq" -- results/runs_v2/E3/rf_aacdpc && git push -q origin "$(git branch --show-current)" && break
      sleep $((5*i))
    done
  fi
done
