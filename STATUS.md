# Recorder status

Shift `20261209T0205-48210101490`, updated 2026-12-09 05:20:32 UTC. Paper only, public data, no keys, no orders.

This shift so far: 17,338 events, 3,534 book snapshots, 25 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 916 | 2 | 05:19:46 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 544 | 0 | 05:20:17 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,196 | 0 | 05:20:32 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 273 | 2 | 05:17:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,342 | 0 | 05:20:29 |
| Anthropic announces its own chip before 2028? | $100 | 2,175 | 2 | 05:20:29 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,647 | 12 | 05:19:51 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,468 | 7 | 05:19:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 777 | 0 | 05:20:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
