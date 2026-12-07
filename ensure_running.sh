#!/bin/bash
# Idempotent: starts recorder supervisor and publisher if not running. Safe to call from cron/.bashrc/anywhere.
cd /home/sandbox/pmrec || exit 1
pgrep -f "[r]un_forever.sh" >/dev/null || { setsid nohup ./run_forever.sh >/dev/null 2>&1 < /dev/null & disown; echo "started supervisor"; }
pgrep -f "[p]ublish_loop.sh" >/dev/null || { setsid nohup ./publish_loop.sh >/dev/null 2>&1 < /dev/null & disown; echo "started publisher"; }
exit 0
