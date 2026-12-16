# Recorder status

Shift `20261216T0555-49730345686`, updated 2026-12-16 10:11:15 UTC. Paper only, public data, no keys, no orders.

This shift so far: 46,236 events, 4,642 book snapshots, 75 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,442 | 27 | 10:10:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,996 | 0 | 10:11:11 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,216 | 4 | 10:11:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,539 | 4 | 10:11:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,664 | 13 | 10:10:29 |
| Anthropic announces its own chip before 2028? | $100 | 3,651 | 3 | 10:11:06 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,859 | 18 | 10:11:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,360 | 0 | 10:11:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,510 | 6 | 10:10:20 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
