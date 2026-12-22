# Recorder status

Shift `20261222T0724-50999743247`, updated 2026-12-22 12:56:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 101,575 events, 6,086 book snapshots, 101 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,998 | 0 | 12:56:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 17,904 | 0 | 12:56:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,045 | 0 | 12:55:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,674 | 74 | 12:56:00 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 10,379 | 0 | 12:55:51 |
| Anthropic announces its own chip before 2028? | $100 | 14,252 | 7 | 12:56:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 19,292 | 0 | 12:56:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,451 | 0 | 12:55:55 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,580 | 20 | 12:55:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
