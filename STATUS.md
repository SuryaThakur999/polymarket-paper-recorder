# Recorder status

Shift `20261230T0002-52642031424`, updated 2026-12-30 04:03:54 UTC. Paper only, public data, no keys, no orders.

This shift so far: 37,615 events, 4,346 book snapshots, 39 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,506 | 0 | 04:03:52 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 354 | 0 | 04:02:44 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,125 | 1 | 04:03:51 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,253 | 0 | 04:03:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 318 | 0 | 03:57:42 |
| Anthropic announces its own chip before 2028? | $100 | 14,181 | 0 | 04:03:44 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,170 | 2 | 04:03:50 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 950 | 0 | 04:03:54 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,758 | 36 | 04:03:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
