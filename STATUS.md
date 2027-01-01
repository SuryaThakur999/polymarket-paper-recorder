# Recorder status

Shift `20270101T1341-53146489494`, updated 2027-01-01 18:12:41 UTC. Paper only, public data, no keys, no orders.

This shift so far: 44,910 events, 4,866 book snapshots, 10 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,388 | 2 | 18:12:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,917 | 0 | 18:10:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,553 | 0 | 18:11:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 923 | 0 | 18:12:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,662 | 0 | 18:12:16 |
| Anthropic announces its own chip before 2028? | $100 | 16,928 | 2 | 18:12:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,757 | 0 | 18:12:41 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,208 | 6 | 18:12:19 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,574 | 0 | 18:12:29 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
