# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 06:41:54 UTC. Paper only, public data, no keys, no orders.

This shift so far: 53,104 events, 5,646 book snapshots, 15 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,076 | 0 | 06:41:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,133 | 0 | 06:41:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,904 | 2 | 06:40:52 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,481 | 0 | 06:41:32 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,788 | 0 | 06:41:29 |
| Anthropic announces its own chip before 2028? | $100 | 13,872 | 0 | 06:41:40 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,685 | 6 | 06:41:38 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,403 | 0 | 06:41:53 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,762 | 7 | 06:41:53 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
