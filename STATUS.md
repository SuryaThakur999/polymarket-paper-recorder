# Recorder status

Shift `20261226T2201-52015081439`, updated 2026-12-27 01:03:16 UTC. Paper only, public data, no keys, no orders.

This shift so far: 33,190 events, 3,254 book snapshots, 26 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,779 | 0 | 01:01:46 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 695 | 0 | 01:03:02 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,818 | 0 | 01:03:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 653 | 0 | 01:03:01 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,396 | 0 | 01:02:47 |
| Anthropic announces its own chip before 2028? | $100 | 6,697 | 0 | 01:03:14 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,663 | 26 | 01:03:16 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,515 | 0 | 01:02:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,974 | 0 | 01:02:55 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
