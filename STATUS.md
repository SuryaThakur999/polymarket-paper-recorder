# Recorder status

Shift `20261220T2335-50695530485`, updated 2026-12-21 05:06:53 UTC. Paper only, public data, no keys, no orders.

This shift so far: 96,635 events, 5,962 book snapshots, 37 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 16,918 | 0 | 05:06:52 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 20,712 | 0 | 05:06:49 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,837 | 1 | 05:06:40 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,414 | 0 | 05:06:18 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,688 | 1 | 05:06:24 |
| Anthropic announces its own chip before 2028? | $100 | 9,313 | 19 | 05:06:40 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 19,258 | 0 | 05:06:46 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,868 | 0 | 05:06:51 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,627 | 16 | 05:06:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
