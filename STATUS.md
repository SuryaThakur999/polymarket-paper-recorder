# Recorder status

Shift `20261211T0316-48704576689`, updated 2026-12-11 09:02:06 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,533 events, 6,248 book snapshots, 22 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,859 | 1 | 09:02:02 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,454 | 0 | 09:00:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,647 | 0 | 09:01:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,055 | 4 | 09:01:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,954 | 0 | 09:01:51 |
| Anthropic announces its own chip before 2028? | $100 | 9,543 | 0 | 09:01:54 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,097 | 0 | 09:02:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,549 | 15 | 09:01:36 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,375 | 2 | 09:01:41 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
