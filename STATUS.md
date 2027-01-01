# Recorder status

Shift `20270101T1341-53146489494`, updated 2027-01-01 18:42:47 UTC. Paper only, public data, no keys, no orders.

This shift so far: 49,499 events, 5,410 book snapshots, 14 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,563 | 2 | 18:42:25 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,251 | 0 | 18:42:14 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,061 | 0 | 18:42:36 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,035 | 0 | 18:42:26 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,994 | 0 | 18:42:47 |
| Anthropic announces its own chip before 2028? | $100 | 17,622 | 4 | 18:42:26 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,770 | 0 | 18:42:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,566 | 8 | 18:40:23 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,638 | 0 | 18:42:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
