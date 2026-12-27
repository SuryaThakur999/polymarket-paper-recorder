# Recorder status

Shift `20261227T1228-52108578341`, updated 2026-12-27 15:30:31 UTC. Paper only, public data, no keys, no orders.

This shift so far: 58,095 events, 3,252 book snapshots, 32 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,910 | 0 | 15:30:24 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,576 | 0 | 15:29:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 15,505 | 0 | 15:30:31 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,664 | 0 | 15:29:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 438 | 0 | 15:30:23 |
| Anthropic announces its own chip before 2028? | $100 | 17,769 | 18 | 15:30:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,200 | 0 | 15:30:26 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,086 | 14 | 15:30:30 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,947 | 0 | 15:30:27 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
