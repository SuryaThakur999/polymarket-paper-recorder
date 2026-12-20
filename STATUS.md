# Recorder status

Shift `20261220T1017-50612398032`, updated 2026-12-20 12:33:45 UTC. Paper only, public data, no keys, no orders.

This shift so far: 43,029 events, 2,468 book snapshots, 2 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,536 | 0 | 12:33:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,844 | 0 | 12:33:45 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,368 | 0 | 12:33:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,642 | 0 | 12:33:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,116 | 2 | 12:32:51 |
| Anthropic announces its own chip before 2028? | $100 | 3,333 | 0 | 12:33:18 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,213 | 0 | 12:33:35 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,918 | 0 | 12:33:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,059 | 0 | 12:33:34 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
