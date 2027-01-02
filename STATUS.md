# Recorder status

Shift `20270102T1222-53296692023`, updated 2027-01-02 17:08:47 UTC. Paper only, public data, no keys, no orders.

This shift so far: 46,014 events, 5,240 book snapshots, 25 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,106 | 0 | 17:08:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,280 | 2 | 17:08:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,265 | 0 | 17:07:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,641 | 0 | 17:08:45 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,616 | 0 | 17:08:37 |
| Anthropic announces its own chip before 2028? | $100 | 4,466 | 2 | 17:07:51 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,040 | 2 | 17:08:29 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,546 | 0 | 17:08:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 14,054 | 19 | 17:08:46 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
