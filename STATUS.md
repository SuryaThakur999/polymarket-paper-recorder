# Recorder status

Shift `20261208T0633-48003223451`, updated 2026-12-08 10:04:28 UTC. Paper only, public data, no keys, no orders.

This shift so far: 17,448 events, 3,828 book snapshots, 34 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 579 | 2 | 10:04:18 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 97 | 0 | 09:38:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 294 | 0 | 10:01:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,971 | 0 | 10:04:19 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,330 | 0 | 10:04:01 |
| Anthropic announces its own chip before 2028? | $100 | 1,610 | 2 | 10:04:19 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,784 | 11 | 10:04:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,283 | 0 | 10:04:27 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,500 | 19 | 10:03:58 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
