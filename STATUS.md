# Recorder status

Shift `20261208T0633-48003223451`, updated 2026-12-08 12:04:45 UTC. Paper only, public data, no keys, no orders.

This shift so far: 27,421 events, 6,096 book snapshots, 52 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 866 | 4 | 12:04:12 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 337 | 0 | 12:04:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,875 | 0 | 12:03:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,843 | 8 | 11:57:09 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,256 | 0 | 12:04:44 |
| Anthropic announces its own chip before 2028? | $100 | 2,869 | 2 | 12:04:40 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,183 | 11 | 12:04:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,911 | 8 | 12:00:47 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,281 | 19 | 12:04:43 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
