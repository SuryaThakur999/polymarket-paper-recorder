# Recorder status

Shift `20261227T1228-52108578341`, updated 2026-12-27 18:01:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 99,094 events, 5,968 book snapshots, 98 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 15,525 | 0 | 18:00:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,210 | 0 | 18:00:50 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 23,883 | 0 | 18:00:45 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,458 | 7 | 18:00:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,635 | 0 | 18:00:38 |
| Anthropic announces its own chip before 2028? | $100 | 27,578 | 77 | 18:00:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,481 | 0 | 18:00:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,081 | 14 | 18:00:12 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 13,243 | 0 | 18:00:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
