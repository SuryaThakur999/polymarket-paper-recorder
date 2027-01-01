# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 04:56:38 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,592 events, 3,764 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,791 | 0 | 04:56:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,831 | 0 | 04:56:31 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,386 | 2 | 04:56:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,217 | 0 | 04:56:33 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,401 | 0 | 04:51:35 |
| Anthropic announces its own chip before 2028? | $100 | 9,368 | 0 | 04:56:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,329 | 0 | 04:55:50 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 862 | 0 | 04:53:38 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,407 | 3 | 04:56:31 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
