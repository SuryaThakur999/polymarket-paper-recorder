# Recorder status

Shift `20270102T1222-53296692023`, updated 2027-01-02 17:53:57 UTC. Paper only, public data, no keys, no orders.

This shift so far: 53,361 events, 6,032 book snapshots, 25 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,474 | 0 | 17:53:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,481 | 2 | 17:52:45 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,665 | 0 | 17:53:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,890 | 0 | 17:53:57 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,081 | 0 | 17:53:55 |
| Anthropic announces its own chip before 2028? | $100 | 5,093 | 2 | 17:53:44 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 12,716 | 2 | 17:53:57 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,105 | 0 | 17:53:30 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 14,856 | 19 | 17:53:53 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
