# Recorder status

Shift `20261217T0058-49946370310`, updated 2026-12-17 05:15:11 UTC. Paper only, public data, no keys, no orders.

This shift so far: 44,742 events, 4,630 book snapshots, 49 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,155 | 0 | 05:15:05 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,703 | 0 | 05:15:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,542 | 15 | 05:14:47 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,489 | 0 | 05:15:10 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,963 | 0 | 05:14:40 |
| Anthropic announces its own chip before 2028? | $100 | 4,169 | 0 | 05:15:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,575 | 33 | 05:15:08 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,043 | 0 | 05:15:06 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,103 | 1 | 05:14:47 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
