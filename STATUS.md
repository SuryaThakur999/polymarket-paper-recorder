# Recorder status

Shift `20270101T0722-53106309445`, updated 2027-01-01 07:53:08 UTC. Paper only, public data, no keys, no orders.

This shift so far: 2,669 events, 574 book snapshots, 17 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 284 | 0 | 07:53:05 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7 | 0 | 07:51:10 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 142 | 0 | 07:52:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 74 | 0 | 07:52:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 124 | 0 | 07:53:04 |
| Anthropic announces its own chip before 2028? | $100 | 893 | 0 | 07:53:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 524 | 3 | 07:52:48 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 126 | 10 | 07:53:03 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 495 | 4 | 07:53:07 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
