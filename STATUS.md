# Recorder status

Shift `20270102T1222-53296697424`, updated 2027-01-02 16:23:42 UTC. Paper only, public data, no keys, no orders.

This shift so far: 39,073 events, 4,340 book snapshots, 25 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 744 | 0 | 16:23:23 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,041 | 2 | 16:22:10 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 784 | 0 | 16:23:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,758 | 0 | 16:23:17 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,326 | 0 | 16:23:26 |
| Anthropic announces its own chip before 2028? | $100 | 3,617 | 2 | 16:23:38 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,559 | 2 | 16:23:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,054 | 0 | 16:23:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 13,190 | 19 | 16:23:37 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
