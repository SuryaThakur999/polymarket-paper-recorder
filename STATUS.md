# Recorder status

Shift `20261220T2335-50695530485`, updated 2026-12-21 04:06:42 UTC. Paper only, public data, no keys, no orders.

This shift so far: 76,926 events, 4,882 book snapshots, 37 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 13,791 | 0 | 04:06:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 16,447 | 0 | 04:06:41 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,364 | 1 | 04:06:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,170 | 0 | 04:06:11 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,853 | 1 | 04:06:19 |
| Anthropic announces its own chip before 2028? | $100 | 7,795 | 19 | 04:06:39 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 16,151 | 0 | 04:06:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,048 | 0 | 04:06:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,307 | 16 | 04:06:39 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
