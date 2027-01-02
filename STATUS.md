# Recorder status

Shift `20270102T1222-53296692023`, updated 2027-01-02 15:38:28 UTC. Paper only, public data, no keys, no orders.

This shift so far: 34,049 events, 3,638 book snapshots, 25 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 669 | 0 | 15:36:15 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,819 | 2 | 15:37:53 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 679 | 0 | 15:38:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,172 | 0 | 15:38:22 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,942 | 0 | 15:38:21 |
| Anthropic announces its own chip before 2028? | $100 | 2,845 | 2 | 15:38:17 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,310 | 2 | 15:38:28 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,255 | 0 | 15:38:28 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 12,360 | 19 | 15:38:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
