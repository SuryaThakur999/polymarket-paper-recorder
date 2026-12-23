# Recorder status

Shift `20261223T1115-51318408411`, updated 2026-12-23 17:01:02 UTC. Paper only, public data, no keys, no orders.

This shift so far: 86,096 events, 6,286 book snapshots, 51 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,442 | 0 | 17:00:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 15,110 | 0 | 17:00:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,812 | 0 | 17:00:29 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,901 | 4 | 17:00:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,751 | 0 | 17:00:52 |
| Anthropic announces its own chip before 2028? | $100 | 9,377 | 26 | 17:00:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 22,821 | 15 | 17:00:54 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,713 | 0 | 17:00:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,169 | 6 | 17:00:37 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
