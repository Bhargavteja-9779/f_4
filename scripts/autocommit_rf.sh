cd /home/user/f_4
BR="$(git branch --show-current)"
while pgrep -f "rprot.e3v2" >/dev/null; do
  sleep 900
  if [ -n "$(git status --porcelain results/runs_v2/E3)" ]; then
    for i in 1 2 3 4; do
      git add results/runs_v2/E3 && git commit -q --no-verify -m "[G.E3] E3 checkpoint (auto) $(date -u +%H:%MZ) | next: continue E3 runs

Co-Authored-By: Claude Opus 4.8 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01CVvjt4wLwUSnFCL7VJnjYq" -- results/runs_v2/E3 && git push -q origin "$BR" && break
      sleep $((5*i))
    done
  fi
done
