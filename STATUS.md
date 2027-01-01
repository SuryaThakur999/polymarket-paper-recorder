# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 06:56:57 UTC. Paper only, public data, no keys, no orders.

This shift so far: 55,060 events, 5,916 book snapshots, 15 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,232 | 0 | 06:56:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,135 | 0 | 06:56:32 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,927 | 2 | 06:54:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,528 | 0 | 06:56:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,881 | 0 | 06:56:27 |
| Anthropic announces its own chip before 2028? | $100 | 14,369 | 0 | 06:56:56 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,277 | 6 | 06:56:47 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,559 | 0 | 06:56:54 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,152 | 7 | 06:56:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
