# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 07:22:33 UTC. Paper only, public data, no keys, no orders.

This shift so far: 7,117 events, 1,112 book snapshots, 17 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 122 | 0 | 07:20:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 346 | 0 | 07:22:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 405 | 0 | 07:22:32 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 150 | 0 | 07:21:43 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 229 | 0 | 07:21:58 |
| Anthropic announces its own chip before 2028? | $100 | 1,067 | 0 | 07:22:32 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,249 | 17 | 07:22:10 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 782 | 0 | 07:22:25 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 767 | 0 | 07:22:26 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
