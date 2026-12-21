# Recorder status

Shift `20261220T1920-50668824986`, updated 2026-12-21 00:06:46 UTC. Paper only, public data, no keys, no orders.

This shift so far: 79,426 events, 5,184 book snapshots, 81 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 13,888 | 0 | 00:06:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,790 | 0 | 00:06:32 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,389 | 2 | 00:06:41 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,140 | 7 | 00:06:06 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,368 | 2 | 00:06:40 |
| Anthropic announces its own chip before 2028? | $100 | 7,365 | 68 | 00:06:45 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 17,209 | 0 | 00:06:38 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,751 | 2 | 00:06:40 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,526 | 0 | 00:06:43 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
