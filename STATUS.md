# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 05:41:46 UTC. Paper only, public data, no keys, no orders.

This shift so far: 47,486 events, 4,580 book snapshots, 11 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,394 | 0 | 05:41:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,126 | 0 | 05:34:27 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,694 | 2 | 05:41:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,327 | 0 | 05:41:07 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,561 | 0 | 05:41:41 |
| Anthropic announces its own chip before 2028? | $100 | 11,556 | 0 | 05:41:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,328 | 6 | 05:41:22 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,150 | 0 | 05:41:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,350 | 3 | 05:41:34 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
