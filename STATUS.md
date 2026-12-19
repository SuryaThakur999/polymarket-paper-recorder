# Recorder status

Shift `20261218T2123-50391251267`, updated 2026-12-19 03:09:13 UTC. Paper only, public data, no keys, no orders.

This shift so far: 84,725 events, 6,234 book snapshots, 48 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,723 | 16 | 03:08:56 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 9,732 | 0 | 03:08:58 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 22,172 | 0 | 03:08:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 6,004 | 16 | 03:09:01 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,282 | 0 | 03:08:30 |
| Anthropic announces its own chip before 2028? | $100 | 5,650 | 0 | 03:08:59 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,237 | 3 | 03:08:43 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,473 | 0 | 03:08:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,452 | 13 | 03:09:01 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
