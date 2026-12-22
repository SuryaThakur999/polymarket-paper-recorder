# Recorder status

Shift `20261222T0724-50999743247`, updated 2026-12-22 12:10:58 UTC. Paper only, public data, no keys, no orders.

This shift so far: 86,485 events, 5,176 book snapshots, 54 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,472 | 0 | 12:09:58 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 14,249 | 0 | 12:10:38 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,992 | 0 | 12:10:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,013 | 27 | 12:10:56 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 9,273 | 0 | 12:10:58 |
| Anthropic announces its own chip before 2028? | $100 | 12,149 | 7 | 12:10:56 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 17,484 | 0 | 12:10:58 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 895 | 0 | 12:10:48 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,958 | 20 | 12:10:53 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
