# Recorder status

Shift `20270102T0333-53242660483`, updated 2027-01-02 07:05:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 21,509 events, 3,812 book snapshots, 43 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 671 | 0 | 07:05:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 540 | 0 | 07:04:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,590 | 0 | 07:05:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,793 | 0 | 07:04:53 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 747 | 0 | 07:04:50 |
| Anthropic announces its own chip before 2028? | $100 | 3,432 | 0 | 07:04:51 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,548 | 15 | 07:04:52 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,141 | 0 | 07:05:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,047 | 28 | 07:04:56 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
