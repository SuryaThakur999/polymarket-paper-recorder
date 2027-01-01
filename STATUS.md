# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 04:41:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 38,014 events, 3,494 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,627 | 0 | 04:41:26 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,716 | 0 | 04:39:13 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,919 | 2 | 04:41:08 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,184 | 0 | 04:41:30 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,397 | 0 | 04:38:42 |
| Anthropic announces its own chip before 2028? | $100 | 7,901 | 0 | 04:41:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,202 | 0 | 04:41:29 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 846 | 0 | 04:40:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,222 | 3 | 04:41:26 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
