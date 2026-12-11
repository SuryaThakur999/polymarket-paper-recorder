# Recorder status

Shift `20261211T0840-48746988222`, updated 2026-12-11 12:41:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 20,905 events, 4,380 book snapshots, 24 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 493 | 0 | 12:38:51 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 966 | 14 | 12:39:10 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 862 | 0 | 12:38:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,822 | 4 | 12:40:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,474 | 0 | 12:41:27 |
| Anthropic announces its own chip before 2028? | $100 | 4,055 | 0 | 12:41:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,119 | 0 | 12:40:31 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,736 | 2 | 12:39:53 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,378 | 4 | 12:41:32 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
