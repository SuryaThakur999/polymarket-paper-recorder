# Recorder status

Shift `20261227T2306-52185675495`, updated 2026-12-28 00:23:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 16,725 events, 1,378 book snapshots, 17 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 643 | 0 | 00:23:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 285 | 0 | 00:22:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,094 | 0 | 00:23:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 568 | 0 | 00:22:42 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 565 | 0 | 00:22:42 |
| Anthropic announces its own chip before 2028? | $100 | 2,461 | 15 | 00:23:02 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,191 | 1 | 00:23:03 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 307 | 1 | 00:22:38 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,611 | 0 | 00:22:55 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
