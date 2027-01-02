# Recorder status

Shift `20270102T1222-53296697424`, updated 2027-01-02 17:38:58 UTC. Paper only, public data, no keys, no orders.

This shift so far: 50,643 events, 5,690 book snapshots, 25 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,409 | 0 | 17:38:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,413 | 2 | 17:38:17 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,458 | 0 | 17:38:18 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,697 | 0 | 17:38:57 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,941 | 0 | 17:38:28 |
| Anthropic announces its own chip before 2028? | $100 | 4,921 | 2 | 17:38:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 12,229 | 2 | 17:38:58 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,041 | 0 | 17:38:48 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 14,536 | 19 | 17:38:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
