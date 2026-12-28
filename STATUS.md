# Recorder status

Shift `20261228T0612-52237484997`, updated 2026-12-28 10:13:42 UTC. Paper only, public data, no keys, no orders.

This shift so far: 60,480 events, 4,432 book snapshots, 89 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,506 | 0 | 10:13:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,254 | 0 | 10:11:53 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,889 | 0 | 10:13:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,167 | 0 | 10:13:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,276 | 0 | 10:13:39 |
| Anthropic announces its own chip before 2028? | $100 | 23,772 | 22 | 10:13:42 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,444 | 65 | 10:13:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,648 | 0 | 10:13:25 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 12,524 | 2 | 10:13:38 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
