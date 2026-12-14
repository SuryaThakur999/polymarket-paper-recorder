# Recorder status

Shift `20261213T2126-49166023585`, updated 2026-12-14 00:57:27 UTC. Paper only, public data, no keys, no orders.

This shift so far: 23,472 events, 3,794 book snapshots, 21 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,305 | 0 | 00:57:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,025 | 10 | 00:57:24 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,122 | 0 | 00:57:05 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 125 | 0 | 00:12:47 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,375 | 0 | 00:57:25 |
| Anthropic announces its own chip before 2028? | $100 | 2,361 | 4 | 00:57:10 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,257 | 0 | 00:57:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,560 | 0 | 00:53:56 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,342 | 7 | 00:57:26 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
