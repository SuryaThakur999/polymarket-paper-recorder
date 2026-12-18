# Recorder status

Shift `20261218T0526-50232183401`, updated 2026-12-18 11:11:48 UTC. Paper only, public data, no keys, no orders.

This shift so far: 100,072 events, 6,232 book snapshots, 24 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 14,838 | 0 | 11:11:10 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 10,535 | 0 | 11:11:16 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 30,255 | 4 | 11:11:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,705 | 6 | 11:11:11 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 12,096 | 10 | 11:11:33 |
| Anthropic announces its own chip before 2028? | $100 | 3,332 | 2 | 11:11:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,492 | 2 | 11:11:31 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 13,093 | 0 | 11:11:27 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,726 | 0 | 11:11:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
