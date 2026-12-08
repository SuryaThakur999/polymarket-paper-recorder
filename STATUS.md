# Recorder status

Shift `20261208T1036-48041447979`, updated 2026-12-08 11:51:53 UTC. Paper only, public data, no keys, no orders.

This shift so far: 6,136 events, 1,412 book snapshots, 17 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 161 | 1 | 11:50:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 173 | 0 | 11:51:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,413 | 0 | 11:50:46 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 537 | 8 | 11:43:34 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,027 | 0 | 11:51:51 |
| Anthropic announces its own chip before 2028? | $100 | 782 | 0 | 11:51:50 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 808 | 4 | 11:51:38 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 786 | 4 | 11:43:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 449 | 0 | 11:51:46 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
