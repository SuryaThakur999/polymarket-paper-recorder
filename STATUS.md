# Recorder status

Shift `20261220T2335-50695530485`, updated 2026-12-21 00:51:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 18,228 events, 1,368 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,115 | 0 | 00:51:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,912 | 0 | 00:51:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,987 | 1 | 00:50:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 474 | 0 | 00:50:44 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 844 | 1 | 00:51:03 |
| Anthropic announces its own chip before 2028? | $100 | 1,636 | 6 | 00:50:44 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,988 | 0 | 00:50:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,551 | 0 | 00:51:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,721 | 0 | 00:51:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
