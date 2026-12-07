#!/bin/bash
cd "$(dirname "$0")"
exec 8>state/publisher.lock; flock -n 8 || exit 0
while true; do python3 publish.py 8>&- >> logs/publish_stdout.log 2>&1 || echo "$(date -u +%FT%TZ) publish failed" >> logs/publish.log; ./github_sync.sh >> logs/github_sync.log 2>&1 || echo "$(date -u +%FT%TZ) github sync failed" >> logs/publish.log; sleep 1200 8>&-; done
