# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 06:26:52 UTC. Paper only, public data, no keys, no orders.

This shift so far: 51,309 events, 5,372 book snapshots, 11 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,898 | 0 | 06:26:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,132 | 0 | 06:22:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,879 | 2 | 06:23:22 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,445 | 0 | 06:26:47 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,690 | 0 | 06:25:57 |
| Anthropic announces its own chip before 2028? | $100 | 13,324 | 0 | 06:26:49 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,610 | 6 | 06:26:46 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,252 | 0 | 06:25:21 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,079 | 3 | 06:26:11 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
