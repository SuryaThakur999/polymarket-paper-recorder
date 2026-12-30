# Recorder status

Shift `20261230T0002-52642031424`, updated 2026-12-30 04:18:56 UTC. Paper only, public data, no keys, no orders.

This shift so far: 39,758 events, 4,616 book snapshots, 39 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,633 | 0 | 04:18:52 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 375 | 0 | 04:17:54 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,372 | 1 | 04:18:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,320 | 0 | 04:18:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 349 | 0 | 04:18:45 |
| Anthropic announces its own chip before 2028? | $100 | 14,884 | 0 | 04:18:51 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,860 | 2 | 04:18:47 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,007 | 0 | 04:18:29 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,958 | 36 | 04:18:43 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
