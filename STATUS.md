# Recorder status

Shift `20261231T2356-53058625598`, updated 2027-01-01 04:43:29 UTC. Paper only, public data, no keys, no orders.

This shift so far: 52,743 events, 5,136 book snapshots, 44 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,470 | 0 | 04:43:27 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,006 | 0 | 04:42:58 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,545 | 2 | 04:43:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,777 | 0 | 04:43:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,984 | 0 | 04:43:27 |
| Anthropic announces its own chip before 2028? | $100 | 11,962 | 0 | 04:43:24 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,807 | 2 | 04:42:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,494 | 0 | 04:43:22 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,698 | 40 | 04:43:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
