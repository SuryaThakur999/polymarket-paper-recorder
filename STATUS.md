# Recorder status

Shift `20261210T0929-48515022146`, updated 2026-12-10 13:30:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 41,093 events, 4,424 book snapshots, 68 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 575 | 0 | 13:30:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 428 | 0 | 13:29:16 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,810 | 30 | 13:29:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 10,043 | 3 | 13:30:10 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,273 | 0 | 13:30:11 |
| Anthropic announces its own chip before 2028? | $100 | 2,822 | 0 | 13:29:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,482 | 27 | 13:30:12 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,249 | 0 | 13:25:24 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,411 | 8 | 13:29:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
