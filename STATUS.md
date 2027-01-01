# Recorder status

Shift `20270101T1341-53146489494`, updated 2027-01-01 15:12:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 14,463 events, 1,640 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,010 | 2 | 15:12:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 239 | 0 | 15:11:59 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 620 | 0 | 15:11:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 329 | 0 | 15:11:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 644 | 0 | 15:11:59 |
| Anthropic announces its own chip before 2028? | $100 | 6,005 | 0 | 15:12:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,643 | 0 | 15:12:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 234 | 0 | 15:12:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,739 | 0 | 15:12:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
