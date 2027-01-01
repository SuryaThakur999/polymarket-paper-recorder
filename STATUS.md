# Recorder status

Shift `20270101T0722-53106309445`, updated 2027-01-01 11:38:44 UTC. Paper only, public data, no keys, no orders.

This shift so far: 38,403 events, 4,638 book snapshots, 64 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,455 | 0 | 11:38:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,386 | 2 | 11:36:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,561 | 0 | 11:38:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 899 | 0 | 11:38:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,000 | 0 | 11:38:33 |
| Anthropic announces its own chip before 2028? | $100 | 11,909 | 7 | 11:38:43 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,288 | 17 | 11:38:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,415 | 17 | 11:37:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,490 | 21 | 11:38:42 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
