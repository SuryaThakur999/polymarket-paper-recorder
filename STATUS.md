# Recorder status

Shift `20261211T0840-48746996012`, updated 2026-12-11 14:11:57 UTC. Paper only, public data, no keys, no orders.

This shift so far: 31,224 events, 6,040 book snapshots, 39 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,629 | 0 | 14:11:24 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,344 | 14 | 14:11:57 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,277 | 6 | 14:11:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,814 | 4 | 14:11:53 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,091 | 0 | 14:11:29 |
| Anthropic announces its own chip before 2028? | $100 | 5,226 | 0 | 14:11:10 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,619 | 0 | 14:11:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,806 | 2 | 14:11:43 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,418 | 13 | 14:11:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
