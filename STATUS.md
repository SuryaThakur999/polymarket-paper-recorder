# Recorder status

Shift `20261226T0000-51867741793`, updated 2026-12-26 05:46:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 72,614 events, 6,194 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,374 | 0 | 05:43:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 376 | 2 | 05:42:24 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,451 | 0 | 05:44:36 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,283 | 0 | 05:45:45 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,173 | 0 | 05:45:48 |
| Anthropic announces its own chip before 2028? | $100 | 27,610 | 0 | 05:46:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,479 | 0 | 05:45:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,006 | 0 | 05:46:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,862 | 4 | 05:45:56 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
