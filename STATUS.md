# Recorder status

Shift `20261227T1228-52108578341`, updated 2026-12-27 14:00:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 27,136 events, 1,638 book snapshots, 16 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,181 | 0 | 13:59:59 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 987 | 0 | 13:59:30 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,999 | 0 | 13:59:48 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 670 | 0 | 13:59:37 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 125 | 0 | 13:54:49 |
| Anthropic announces its own chip before 2028? | $100 | 9,218 | 16 | 14:00:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,663 | 0 | 14:00:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,143 | 0 | 13:59:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,150 | 0 | 13:59:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
