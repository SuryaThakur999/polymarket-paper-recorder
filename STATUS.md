# Recorder status

Shift `20261219T1052-50478487883`, updated 2026-12-19 16:23:53 UTC. Paper only, public data, no keys, no orders.

This shift so far: 71,653 events, 5,946 book snapshots, 34 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,500 | 2 | 16:23:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,551 | 1 | 16:23:52 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 17,541 | 16 | 16:23:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,934 | 1 | 16:23:53 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,577 | 0 | 16:23:49 |
| Anthropic announces its own chip before 2028? | $100 | 7,689 | 0 | 16:23:51 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,080 | 3 | 16:23:51 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,389 | 3 | 16:23:43 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,392 | 8 | 16:23:45 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
