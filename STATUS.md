# Recorder status

Shift `20261230T0002-52642031424`, updated 2026-12-30 05:48:25 UTC. Paper only, public data, no keys, no orders.

This shift so far: 53,609 events, 6,200 book snapshots, 39 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,738 | 0 | 05:48:15 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 491 | 0 | 05:30:16 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,212 | 1 | 05:48:15 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,367 | 0 | 05:48:06 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 623 | 0 | 05:48:04 |
| Anthropic announces its own chip before 2028? | $100 | 18,056 | 0 | 05:48:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 13,041 | 2 | 05:48:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,508 | 0 | 05:47:55 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,573 | 36 | 05:48:16 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
