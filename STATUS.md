# Recorder status

Shift `20270102T1222-53296692023`, updated 2027-01-02 14:38:15 UTC. Paper only, public data, no keys, no orders.

This shift so far: 24,559 events, 2,552 book snapshots, 19 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 609 | 0 | 14:37:13 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 940 | 0 | 14:37:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 475 | 0 | 14:37:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,214 | 0 | 14:38:04 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,390 | 0 | 14:38:07 |
| Anthropic announces its own chip before 2028? | $100 | 2,097 | 0 | 14:37:56 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,233 | 2 | 14:38:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,844 | 0 | 14:38:08 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,758 | 17 | 14:38:10 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
