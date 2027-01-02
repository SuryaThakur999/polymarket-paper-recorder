# Recorder status

Shift `20270102T0333-53242665837`, updated 2027-01-02 07:05:13 UTC. Paper only, public data, no keys, no orders.

This shift so far: 21,519 events, 3,794 book snapshots, 43 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 671 | 0 | 07:05:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 539 | 0 | 07:04:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,591 | 0 | 07:05:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,791 | 0 | 07:04:53 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 748 | 0 | 07:05:07 |
| Anthropic announces its own chip before 2028? | $100 | 3,432 | 0 | 07:04:51 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,553 | 15 | 07:05:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,148 | 0 | 07:05:12 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,046 | 28 | 07:05:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
