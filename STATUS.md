# Recorder status

Shift `20261210T2240-48664799988`, updated 2026-12-11 03:26:27 UTC. Paper only, public data, no keys, no orders.

This shift so far: 29,776 events, 5,214 book snapshots, 16 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 917 | 2 | 03:26:22 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,083 | 0 | 03:26:26 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,440 | 0 | 03:26:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,716 | 1 | 03:25:50 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,101 | 0 | 03:26:26 |
| Anthropic announces its own chip before 2028? | $100 | 2,801 | 0 | 03:25:32 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,230 | 5 | 03:26:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,908 | 4 | 03:26:09 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,580 | 4 | 03:25:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
