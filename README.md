Polymarket paper reward-bot data recorder (phase 1). PUBLIC read-only data. No keys, no wallet, no orders.
recorder.py: WS+REST recorder into data/pmrec.sqlite. run_forever.sh: supervisor. ensure_running.sh: idempotent (re)start of recorder supervisor + publisher. publish.py: status page + gz CSV export + Netlify deploy. select_markets.py/pick.py: market selection.
Revive after a workspace restart: bash /home/sandbox/pmrec/ensure_running.sh
