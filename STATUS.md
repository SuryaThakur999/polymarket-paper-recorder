# Recorder status

Shift `20270101T0722-53106309445`, updated 2027-01-01 11:53:46 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,649 events, 4,908 book snapshots, 64 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,638 | 0 | 11:53:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,416 | 2 | 11:53:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,661 | 0 | 11:53:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 973 | 0 | 11:53:29 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,140 | 0 | 11:53:23 |
| Anthropic announces its own chip before 2028? | $100 | 12,862 | 7 | 11:53:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,496 | 17 | 11:53:41 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,496 | 17 | 11:53:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,967 | 21 | 11:53:41 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
