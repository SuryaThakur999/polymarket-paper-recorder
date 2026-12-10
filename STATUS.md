# Recorder status

Shift `20261210T0929-48515022146`, updated 2026-12-10 10:59:45 UTC. Paper only, public data, no keys, no orders.

This shift so far: 13,145 events, 1,706 book snapshots, 33 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 208 | 0 | 10:59:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 177 | 0 | 10:58:42 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,231 | 30 | 10:59:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,510 | 3 | 10:59:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,068 | 0 | 10:59:08 |
| Anthropic announces its own chip before 2028? | $100 | 1,222 | 0 | 10:59:17 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,005 | 0 | 10:59:37 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,993 | 0 | 10:58:18 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 731 | 0 | 10:58:56 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
