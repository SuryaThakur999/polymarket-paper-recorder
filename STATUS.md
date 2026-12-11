# Recorder status

Shift `20261211T0316-48704576689`, updated 2026-12-11 06:32:30 UTC. Paper only, public data, no keys, no orders.

This shift so far: 21,200 events, 3,524 book snapshots, 16 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,422 | 1 | 06:32:05 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 675 | 0 | 06:32:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,813 | 0 | 06:32:19 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,541 | 0 | 06:32:18 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,662 | 0 | 06:32:22 |
| Anthropic announces its own chip before 2028? | $100 | 5,211 | 0 | 06:32:22 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,605 | 0 | 06:32:24 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,626 | 15 | 06:31:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,645 | 0 | 06:32:26 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
