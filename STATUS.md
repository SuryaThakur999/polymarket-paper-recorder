# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 08:37:44 UTC. Paper only, public data, no keys, no orders.

This shift so far: 20,022 events, 2,452 book snapshots, 25 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 525 | 0 | 08:36:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 682 | 0 | 08:37:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,071 | 0 | 08:37:42 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 351 | 0 | 08:36:56 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 499 | 0 | 08:34:55 |
| Anthropic announces its own chip before 2028? | $100 | 2,324 | 0 | 08:37:39 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,042 | 19 | 08:37:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,539 | 0 | 08:37:29 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,989 | 6 | 08:37:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
