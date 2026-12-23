# Recorder status

Shift `20261223T1115-51318408411`, updated 2026-12-23 15:01:29 UTC. Paper only, public data, no keys, no orders.

This shift so far: 57,429 events, 4,096 book snapshots, 36 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,639 | 0 | 15:00:26 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 10,795 | 0 | 15:01:28 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,736 | 0 | 15:01:15 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,003 | 0 | 15:01:10 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,281 | 0 | 15:01:18 |
| Anthropic announces its own chip before 2028? | $100 | 5,364 | 26 | 15:01:13 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 14,019 | 4 | 15:01:25 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 450 | 0 | 15:01:28 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,142 | 6 | 15:01:29 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
