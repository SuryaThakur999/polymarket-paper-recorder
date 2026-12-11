# Recorder status

Shift `20261211T0317-48704584278`, updated 2026-12-11 08:32:55 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,043 events, 5,760 book snapshots, 20 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,786 | 1 | 08:32:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,305 | 0 | 08:32:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,585 | 0 | 08:32:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,918 | 4 | 08:28:43 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,214 | 0 | 08:32:55 |
| Anthropic announces its own chip before 2028? | $100 | 8,888 | 0 | 08:32:54 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,862 | 0 | 08:32:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,388 | 15 | 08:32:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,098 | 0 | 08:32:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
