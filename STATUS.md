# Recorder status

Shift `20270102T1222-53296697424`, updated 2027-01-02 16:38:44 UTC. Paper only, public data, no keys, no orders.

This shift so far: 41,533 events, 4,610 book snapshots, 25 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 804 | 0 | 16:38:27 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,115 | 2 | 16:37:08 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 947 | 0 | 16:38:16 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,026 | 0 | 16:38:44 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,464 | 0 | 16:38:40 |
| Anthropic announces its own chip before 2028? | $100 | 3,949 | 2 | 16:38:39 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,103 | 2 | 16:38:44 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,598 | 0 | 16:38:43 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 13,528 | 19 | 16:38:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
