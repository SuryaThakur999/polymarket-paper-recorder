# Recorder status

Shift `20261222T1229-51057532491`, updated 2026-12-22 17:45:47 UTC. Paper only, public data, no keys, no orders.

This shift so far: 101,245 events, 5,744 book snapshots, 43 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,097 | 0 | 17:45:44 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 16,539 | 0 | 17:45:44 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 17,242 | 0 | 17:45:47 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,569 | 34 | 17:45:45 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 11,295 | 0 | 17:45:24 |
| Anthropic announces its own chip before 2028? | $100 | 15,025 | 2 | 17:45:47 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 21,876 | 0 | 17:45:40 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,549 | 0 | 17:37:52 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,053 | 7 | 17:45:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
