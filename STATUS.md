# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 07:37:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 9,095 events, 1,384 book snapshots, 19 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 305 | 0 | 07:32:03 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 387 | 0 | 07:34:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 618 | 0 | 07:37:21 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 189 | 0 | 07:37:27 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 300 | 0 | 07:37:14 |
| Anthropic announces its own chip before 2028? | $100 | 1,292 | 0 | 07:37:28 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,128 | 19 | 07:37:27 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 957 | 0 | 07:37:33 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 919 | 0 | 07:36:53 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
