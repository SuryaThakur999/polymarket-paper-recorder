# Recorder status

Shift `20261220T2335-50695530485`, updated 2026-12-21 04:51:50 UTC. Paper only, public data, no keys, no orders.

This shift so far: 91,303 events, 5,692 book snapshots, 37 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 16,115 | 0 | 04:51:47 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 19,610 | 0 | 04:51:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,429 | 1 | 04:51:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,353 | 0 | 04:51:11 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,470 | 1 | 04:51:45 |
| Anthropic announces its own chip before 2028? | $100 | 9,005 | 19 | 04:51:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 18,297 | 0 | 04:51:47 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,714 | 0 | 04:51:50 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,310 | 16 | 04:51:48 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
