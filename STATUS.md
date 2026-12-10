# Recorder status

Shift `20261209T1859-48380363572`, updated 2026-12-10 00:44:21 UTC. Paper only, public data, no keys, no orders.

This shift so far: 37,500 events, 6,240 book snapshots, 49 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,236 | 0 | 00:44:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 733 | 18 | 00:44:09 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,888 | 14 | 00:42:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,187 | 13 | 00:44:09 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,800 | 0 | 00:44:03 |
| Anthropic announces its own chip before 2028? | $100 | 4,921 | 0 | 00:44:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,954 | 2 | 00:43:43 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,296 | 0 | 00:44:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,485 | 2 | 00:44:11 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
