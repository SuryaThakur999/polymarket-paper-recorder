# Recorder status

Shift `20261223T2234-51454391220`, updated 2026-12-24 03:06:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 74,040 events, 4,874 book snapshots, 22 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,438 | 0 | 03:06:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 19,092 | 14 | 03:04:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,839 | 0 | 03:05:22 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,476 | 2 | 03:05:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,007 | 0 | 03:06:05 |
| Anthropic announces its own chip before 2028? | $100 | 12,109 | 2 | 03:06:06 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,899 | 4 | 03:06:02 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,643 | 0 | 03:06:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,538 | 0 | 03:06:07 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
