# Recorder status

Shift `20261230T1907-52819802098`, updated 2026-12-31 00:08:34 UTC. Paper only, public data, no keys, no orders.

This shift so far: 51,962 events, 5,452 book snapshots, 43 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,682 | 2 | 00:08:13 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 208 | 5 | 00:07:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,259 | 2 | 00:08:33 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,897 | 0 | 00:08:22 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,868 | 0 | 00:08:23 |
| Anthropic announces its own chip before 2028? | $100 | 17,940 | 0 | 00:08:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,918 | 0 | 00:08:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,343 | 0 | 00:08:19 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,848 | 34 | 00:08:27 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
