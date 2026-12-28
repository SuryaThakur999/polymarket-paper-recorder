# Recorder status

Shift `20261228T0612-52237484997`, updated 2026-12-28 11:58:06 UTC. Paper only, public data, no keys, no orders.

This shift so far: 94,583 events, 6,380 book snapshots, 92 trades, 4 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,488 | 0 | 11:55:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,041 | 0 | 11:57:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 18,295 | 0 | 11:57:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,333 | 0 | 11:57:57 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,799 | 0 | 11:56:45 |
| Anthropic announces its own chip before 2028? | $100 | 35,139 | 22 | 11:57:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,114 | 65 | 11:57:58 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,447 | 0 | 11:57:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 15,927 | 5 | 11:57:47 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
