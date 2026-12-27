# Recorder status

Shift `20261226T2201-52015081439`, updated 2026-12-27 00:03:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 21,205 events, 2,192 book snapshots, 26 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,209 | 0 | 00:01:35 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 540 | 0 | 00:03:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,887 | 0 | 00:02:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 461 | 0 | 00:02:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,577 | 0 | 00:03:05 |
| Anthropic announces its own chip before 2028? | $100 | 4,624 | 0 | 00:03:05 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,005 | 26 | 00:03:02 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 874 | 0 | 00:03:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,028 | 0 | 00:03:01 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
