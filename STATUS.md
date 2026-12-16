# Recorder status

Shift `20261216T0555-49730338391`, updated 2026-12-16 10:11:20 UTC. Paper only, public data, no keys, no orders.

This shift so far: 46,256 events, 4,660 book snapshots, 75 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,442 | 27 | 10:10:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,996 | 0 | 10:11:11 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,218 | 4 | 10:11:16 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,540 | 4 | 10:11:18 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,664 | 13 | 10:10:29 |
| Anthropic announces its own chip before 2028? | $100 | 3,651 | 3 | 10:11:16 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,857 | 18 | 10:11:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,369 | 0 | 10:11:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,519 | 6 | 10:11:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
