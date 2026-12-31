# Recorder status

Shift `20261231T0319-52892965437`, updated 2026-12-31 05:05:48 UTC. Paper only, public data, no keys, no orders.

This shift so far: 18,423 events, 1,924 book snapshots, 30 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,223 | 1 | 05:05:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 700 | 0 | 05:05:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,087 | 0 | 05:05:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,212 | 0 | 05:05:24 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,051 | 0 | 05:05:42 |
| Anthropic announces its own chip before 2028? | $100 | 4,202 | 0 | 05:05:47 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,902 | 0 | 05:05:27 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 561 | 0 | 05:05:26 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,485 | 29 | 05:05:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
