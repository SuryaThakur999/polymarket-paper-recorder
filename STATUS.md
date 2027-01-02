# Recorder status

Shift `20270102T1222-53296692023`, updated 2027-01-02 13:07:56 UTC. Paper only, public data, no keys, no orders.

This shift so far: 8,376 events, 872 book snapshots, 13 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 158 | 0 | 13:06:36 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 361 | 0 | 13:07:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 84 | 0 | 13:06:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 505 | 0 | 13:07:46 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 467 | 0 | 13:07:42 |
| Anthropic announces its own chip before 2028? | $100 | 686 | 0 | 13:07:51 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,238 | 2 | 13:07:35 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 366 | 0 | 13:07:51 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,511 | 11 | 13:07:54 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
