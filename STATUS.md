# Recorder status

Shift `20270102T1222-53296697424`, updated 2027-01-02 15:08:24 UTC. Paper only, public data, no keys, no orders.

This shift so far: 28,624 events, 3,004 book snapshots, 20 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 647 | 0 | 15:06:16 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,211 | 0 | 15:08:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 582 | 0 | 15:08:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,691 | 0 | 15:08:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,690 | 0 | 15:08:12 |
| Anthropic announces its own chip before 2028? | $100 | 2,504 | 0 | 15:08:18 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,171 | 2 | 15:08:24 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,523 | 0 | 15:08:22 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,605 | 18 | 15:08:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
