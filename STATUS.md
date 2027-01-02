# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 08:07:40 UTC. Paper only, public data, no keys, no orders.

This shift so far: 15,818 events, 1,906 book snapshots, 19 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 312 | 0 | 07:48:34 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 513 | 0 | 08:06:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 856 | 0 | 08:07:22 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 270 | 0 | 08:07:29 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 355 | 0 | 08:06:30 |
| Anthropic announces its own chip before 2028? | $100 | 1,782 | 0 | 08:07:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,095 | 19 | 08:07:35 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,241 | 0 | 08:06:43 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,394 | 0 | 08:07:30 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
