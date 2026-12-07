#!/bin/bash
# supervisor: restarts recorder if it exits. Idempotent start via lock.
cd "$(dirname "$0")"
exec 9>state/supervisor.lock; flock -n 9 || { echo "supervisor already running"; exit 0; }
while true; do python3 recorder.py >> logs/stdout.log 2>&1; echo "$(date -u +%FT%TZ) recorder exited code $?, restarting in 5s" >> logs/supervisor.log; sleep 5; done
