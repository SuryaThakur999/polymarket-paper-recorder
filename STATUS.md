# Recorder status

Shift `20261223T1115-51318408411`, updated 2026-12-23 16:16:42 UTC. Paper only, public data, no keys, no orders.

This shift so far: 73,595 events, 5,492 book snapshots, 50 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,288 | 0 | 16:14:28 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 13,573 | 0 | 16:16:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,621 | 0 | 16:16:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,607 | 4 | 16:16:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,095 | 0 | 16:16:32 |
| Anthropic announces its own chip before 2028? | $100 | 7,865 | 26 | 16:16:42 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 17,649 | 14 | 16:16:36 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,571 | 0 | 16:16:39 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,326 | 6 | 16:16:37 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
