# Recorder status

Shift `20261229T1803-52581323628`, updated 2026-12-29 21:05:36 UTC. Paper only, public data, no keys, no orders.

This shift so far: 33,574 events, 3,256 book snapshots, 35 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,213 | 1 | 21:05:11 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 304 | 0 | 21:03:42 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,154 | 8 | 21:05:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,358 | 0 | 21:05:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,051 | 0 | 21:05:20 |
| Anthropic announces its own chip before 2028? | $100 | 11,393 | 0 | 21:05:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,952 | 0 | 21:05:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 740 | 0 | 21:05:35 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,409 | 26 | 21:05:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
