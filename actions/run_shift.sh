#!/bin/bash
# One recording shift on a GitHub Actions runner. Chunks are pushed to the `data` branch every 15 minutes.
set -u
export PMREC_SHIFT="$(date -u +%Y%m%dT%H%M)-${GITHUB_RUN_ID:-local}"
mkdir -p data logs state
git config user.name "recorder-bot"; git config user.email "recorder-bot@users.noreply.github.com"
git fetch origin data 2>/dev/null
if git rev-parse --verify -q origin/data >/dev/null; then
  git worktree add -B data ../datawt origin/data
else
  git worktree add --detach ../datawt && (cd ../datawt && git checkout -q --orphan data && git rm -rq -f . 2>/dev/null; true)
fi
timeout 20700 python3 recorder.py >> logs/stdout.log 2>&1 &
REC=$!
echo "shift $PMREC_SHIFT recorder pid $REC"
while kill -0 $REC 2>/dev/null; do
  for i in $(seq 90); do kill -0 $REC 2>/dev/null || break; sleep 10; done
  python3 actions/export_chunks.py data/pmrec.sqlite ../datawt "$PMREC_SHIFT" state/export_state.json || echo "export failed"
done
wait $REC
python3 actions/export_chunks.py data/pmrec.sqlite ../datawt "$PMREC_SHIFT" state/export_state.json || echo "final export failed"
tail -20 logs/recorder.log
