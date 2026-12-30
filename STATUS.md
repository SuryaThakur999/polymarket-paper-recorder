# Recorder status

Shift `20261230T0002-52642031424`, updated 2026-12-30 00:18:17 UTC. Paper only, public data, no keys, no orders.

This shift so far: 2,516 events, 288 book snapshots, 3 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 215 | 0 | 00:17:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 32 | 0 | 00:17:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 485 | 1 | 00:18:13 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 65 | 0 | 00:18:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 22 | 0 | 00:14:24 |
| Anthropic announces its own chip before 2028? | $100 | 740 | 0 | 00:18:15 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 266 | 0 | 00:18:16 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 56 | 0 | 00:18:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 635 | 2 | 00:18:10 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
