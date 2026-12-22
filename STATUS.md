# Recorder status

Shift `20261222T0724-50999752895`, updated 2026-12-22 12:56:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 101,496 events, 6,086 book snapshots, 101 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,992 | 0 | 12:55:57 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 17,888 | 0 | 12:56:04 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,049 | 0 | 12:55:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,667 | 74 | 12:56:00 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 10,379 | 0 | 12:55:51 |
| Anthropic announces its own chip before 2028? | $100 | 14,233 | 7 | 12:55:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 19,258 | 0 | 12:56:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,451 | 0 | 12:55:55 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,580 | 20 | 12:55:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
