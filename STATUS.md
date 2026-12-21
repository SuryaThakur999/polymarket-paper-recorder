# Recorder status

Shift `20261220T2335-50695530485`, updated 2026-12-21 05:21:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 101,342 events, 6,214 book snapshots, 37 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 17,784 | 0 | 05:20:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 21,979 | 0 | 05:20:58 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,093 | 1 | 05:19:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,472 | 0 | 05:20:51 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,858 | 1 | 05:20:42 |
| Anthropic announces its own chip before 2028? | $100 | 9,569 | 19 | 05:20:32 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 20,379 | 0 | 05:20:40 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,363 | 0 | 05:21:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,845 | 16 | 05:20:10 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
