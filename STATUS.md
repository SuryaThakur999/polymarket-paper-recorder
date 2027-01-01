# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 03:26:24 UTC. Paper only, public data, no keys, no orders.

This shift so far: 23,574 events, 2,162 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,053 | 0 | 03:26:02 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,669 | 0 | 03:24:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,318 | 2 | 03:26:24 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,527 | 0 | 03:26:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 980 | 0 | 03:26:10 |
| Anthropic announces its own chip before 2028? | $100 | 5,626 | 0 | 03:26:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,350 | 0 | 03:26:12 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 649 | 0 | 03:26:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,402 | 3 | 03:26:14 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
