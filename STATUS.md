# Recorder status

Shift `20261211T0840-48746996012`, updated 2026-12-11 11:26:31 UTC. Paper only, public data, no keys, no orders.

This shift so far: 16,116 events, 3,084 book snapshots, 23 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 361 | 0 | 11:25:39 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 670 | 13 | 11:26:26 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 579 | 0 | 11:26:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,515 | 4 | 11:19:08 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,414 | 0 | 11:26:31 |
| Anthropic announces its own chip before 2028? | $100 | 2,699 | 0 | 11:26:30 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,737 | 0 | 11:26:30 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,243 | 2 | 11:26:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,898 | 4 | 11:26:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
