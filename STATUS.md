# Recorder status

Shift `20261211T0331-48706429882`, updated 2026-12-11 09:17:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 41,590 events, 6,194 book snapshots, 22 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,744 | 1 | 09:12:57 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,379 | 0 | 09:16:57 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,251 | 0 | 09:13:55 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,079 | 4 | 09:16:22 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,696 | 0 | 09:16:36 |
| Anthropic announces its own chip before 2028? | $100 | 9,592 | 0 | 09:16:30 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,147 | 0 | 09:16:24 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,395 | 15 | 09:16:20 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,307 | 2 | 09:16:53 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
