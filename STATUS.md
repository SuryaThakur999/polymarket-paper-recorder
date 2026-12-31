# Recorder status

Shift `20261231T0625-52915599238`, updated 2026-12-31 09:26:46 UTC. Paper only, public data, no keys, no orders.

This shift so far: 33,504 events, 3,298 book snapshots, 7 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,502 | 0 | 09:26:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,402 | 0 | 09:19:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,422 | 0 | 09:26:40 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,881 | 0 | 09:26:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,518 | 0 | 09:26:43 |
| Anthropic announces its own chip before 2028? | $100 | 8,677 | 0 | 09:26:42 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,919 | 0 | 09:26:35 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 800 | 0 | 09:26:44 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,383 | 7 | 09:26:43 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
