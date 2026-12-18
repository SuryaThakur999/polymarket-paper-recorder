# Recorder status

Shift `20261218T1040-50278086955`, updated 2026-12-18 14:11:08 UTC. Paper only, public data, no keys, no orders.

This shift so far: 56,391 events, 3,888 book snapshots, 2 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,398 | 0 | 14:10:55 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,718 | 0 | 14:10:02 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 16,903 | 2 | 14:11:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,210 | 0 | 14:10:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,952 | 0 | 14:10:20 |
| Anthropic announces its own chip before 2028? | $100 | 3,192 | 0 | 14:11:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,391 | 0 | 14:11:07 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,231 | 0 | 14:11:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,396 | 0 | 14:10:55 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
