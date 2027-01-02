# Recorder status

Shift `20270102T1222-53296697424`, updated 2027-01-02 13:23:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 14,343 events, 1,108 book snapshots, 15 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 298 | 0 | 13:20:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 511 | 0 | 13:22:28 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 100 | 0 | 13:17:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 647 | 0 | 13:23:03 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 627 | 0 | 13:22:37 |
| Anthropic announces its own chip before 2028? | $100 | 956 | 0 | 13:23:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,538 | 2 | 13:23:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 566 | 0 | 13:23:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,100 | 13 | 13:23:04 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
