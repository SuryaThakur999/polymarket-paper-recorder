# Recorder status

Shift `20261222T0724-50999752895`, updated 2026-12-22 10:40:33 UTC. Paper only, public data, no keys, no orders.

This shift so far: 58,322 events, 3,598 book snapshots, 36 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,172 | 0 | 10:40:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 9,155 | 0 | 10:40:27 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,981 | 0 | 10:40:29 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,076 | 9 | 10:40:00 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,608 | 0 | 10:40:28 |
| Anthropic announces its own chip before 2028? | $100 | 8,696 | 7 | 10:40:29 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 12,878 | 0 | 10:40:25 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 136 | 0 | 10:15:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,620 | 20 | 10:40:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
