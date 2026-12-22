# Recorder status

Shift `20261222T1229-51057542164`, updated 2026-12-22 15:15:16 UTC. Paper only, public data, no keys, no orders.

This shift so far: 57,624 events, 3,024 book snapshots, 41 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,372 | 0 | 15:14:22 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 9,900 | 0 | 15:14:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,966 | 0 | 15:15:08 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,933 | 32 | 15:14:43 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,144 | 0 | 15:15:13 |
| Anthropic announces its own chip before 2028? | $100 | 7,579 | 2 | 15:15:08 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 13,179 | 0 | 15:15:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,211 | 0 | 15:15:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,340 | 7 | 15:15:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
