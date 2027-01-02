# Recorder status

Shift `20270102T1222-53296697424`, updated 2027-01-02 17:08:53 UTC. Paper only, public data, no keys, no orders.

This shift so far: 45,996 events, 5,150 book snapshots, 25 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,103 | 0 | 17:08:49 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,274 | 2 | 17:08:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,259 | 0 | 17:07:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,653 | 0 | 17:08:51 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,611 | 0 | 17:08:48 |
| Anthropic announces its own chip before 2028? | $100 | 4,465 | 2 | 17:07:51 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,026 | 2 | 17:08:29 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,555 | 0 | 17:08:53 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 14,050 | 19 | 17:08:49 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
