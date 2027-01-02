# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 08:22:42 UTC. Paper only, public data, no keys, no orders.

This shift so far: 18,146 events, 2,182 book snapshots, 25 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 439 | 0 | 08:22:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 641 | 0 | 08:22:41 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 909 | 0 | 08:22:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 317 | 0 | 08:22:12 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 444 | 0 | 08:22:42 |
| Anthropic announces its own chip before 2028? | $100 | 2,050 | 0 | 08:22:40 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,302 | 19 | 08:22:36 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,361 | 0 | 08:22:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,683 | 6 | 08:22:40 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
