# Recorder status

Shift `20261211T0840-48746996012`, updated 2026-12-11 11:41:34 UTC. Paper only, public data, no keys, no orders.

This shift so far: 17,062 events, 3,336 book snapshots, 24 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 396 | 0 | 11:40:21 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 722 | 14 | 11:41:24 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 643 | 0 | 11:41:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,561 | 4 | 11:40:39 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,588 | 0 | 11:41:33 |
| Anthropic announces its own chip before 2028? | $100 | 3,018 | 0 | 11:41:30 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,828 | 0 | 11:41:11 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,291 | 2 | 11:41:08 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,015 | 4 | 11:41:31 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
