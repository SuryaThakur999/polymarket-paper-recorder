# Recorder status

Shift `20261220T1017-50612393494`, updated 2026-12-20 14:04:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 70,455 events, 4,126 book snapshots, 7 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 12,631 | 5 | 14:03:51 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,231 | 0 | 14:03:48 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,043 | 0 | 14:04:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,937 | 0 | 14:03:37 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,651 | 2 | 14:04:01 |
| Anthropic announces its own chip before 2028? | $100 | 5,814 | 0 | 14:03:52 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,855 | 0 | 14:04:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,419 | 0 | 14:04:04 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,874 | 0 | 14:03:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
