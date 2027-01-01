# Recorder status

Shift `20270101T0722-53106309445`, updated 2027-01-01 12:53:56 UTC. Paper only, public data, no keys, no orders.

This shift so far: 48,290 events, 5,988 book snapshots, 64 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,015 | 0 | 12:53:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,607 | 2 | 12:52:34 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,022 | 0 | 12:53:49 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,206 | 0 | 12:53:49 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,661 | 0 | 12:53:49 |
| Anthropic announces its own chip before 2028? | $100 | 16,093 | 7 | 12:53:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,738 | 17 | 12:53:56 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,663 | 17 | 12:53:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,285 | 21 | 12:53:53 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
