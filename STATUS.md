# Recorder status

Shift `20270101T1341-53146489494`, updated 2027-01-01 15:27:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 16,914 events, 1,910 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,103 | 2 | 15:27:11 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 371 | 0 | 15:27:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 708 | 0 | 15:25:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 391 | 0 | 15:27:09 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 780 | 0 | 15:26:40 |
| Anthropic announces its own chip before 2028? | $100 | 6,812 | 0 | 15:27:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,909 | 0 | 15:27:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 278 | 0 | 15:26:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,562 | 0 | 15:27:09 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
