# Recorder status

Shift `20261218T1040-50278094991`, updated 2026-12-18 16:25:43 UTC. Paper only, public data, no keys, no orders.

This shift so far: 81,512 events, 6,286 book snapshots, 37 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 9,376 | 0 | 16:25:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,778 | 0 | 16:25:29 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 24,353 | 2 | 16:25:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,946 | 0 | 16:25:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,275 | 4 | 16:25:13 |
| Anthropic announces its own chip before 2028? | $100 | 5,035 | 2 | 16:25:32 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,740 | 22 | 16:25:31 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 9,994 | 0 | 16:25:23 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,015 | 7 | 16:25:19 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
