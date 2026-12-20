# Recorder status

Shift `20261220T1017-50612393494`, updated 2026-12-20 14:34:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 79,223 events, 4,652 book snapshots, 11 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 14,237 | 5 | 14:34:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,130 | 0 | 14:34:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 15,601 | 0 | 14:34:08 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,463 | 0 | 14:34:07 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,041 | 2 | 14:33:46 |
| Anthropic announces its own chip before 2028? | $100 | 6,700 | 0 | 14:33:17 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,343 | 0 | 14:34:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,673 | 0 | 14:34:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,035 | 4 | 14:34:09 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
