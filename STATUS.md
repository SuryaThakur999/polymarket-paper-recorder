# Recorder status

Shift `20261223T1115-51318408411`, updated 2026-12-23 16:01:39 UTC. Paper only, public data, no keys, no orders.

This shift so far: 69,858 events, 5,222 book snapshots, 50 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,222 | 0 | 16:01:28 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 13,239 | 0 | 16:01:19 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,357 | 0 | 16:01:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,504 | 4 | 16:01:32 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,778 | 0 | 16:01:28 |
| Anthropic announces its own chip before 2028? | $100 | 7,382 | 26 | 16:01:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 16,348 | 14 | 16:01:37 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,034 | 0 | 16:01:38 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,994 | 6 | 16:01:37 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
