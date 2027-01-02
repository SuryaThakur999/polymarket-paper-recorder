# Recorder status

Shift `20270102T1222-53296697424`, updated 2027-01-02 14:53:22 UTC. Paper only, public data, no keys, no orders.

This shift so far: 26,726 events, 2,732 book snapshots, 19 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 617 | 0 | 14:48:36 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,048 | 0 | 14:51:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 510 | 0 | 14:52:45 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,424 | 0 | 14:53:18 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,553 | 0 | 14:53:07 |
| Anthropic announces its own chip before 2028? | $100 | 2,345 | 0 | 14:53:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,663 | 2 | 14:53:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,264 | 0 | 14:53:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,302 | 17 | 14:53:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
