# Recorder status

Shift `20261208T0633-48003223451`, updated 2026-12-08 11:19:39 UTC. Paper only, public data, no keys, no orders.

This shift so far: 23,346 events, 5,250 book snapshots, 51 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 716 | 4 | 11:19:33 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 214 | 0 | 11:18:52 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 599 | 0 | 11:19:33 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,756 | 7 | 11:19:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,467 | 0 | 11:19:12 |
| Anthropic announces its own chip before 2028? | $100 | 2,311 | 2 | 11:19:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,593 | 11 | 11:19:31 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,726 | 8 | 11:17:27 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,964 | 19 | 11:19:28 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
