# Recorder status

Shift `20270102T1222-53296692023`, updated 2027-01-02 17:23:51 UTC. Paper only, public data, no keys, no orders.

This shift so far: 48,610 events, 5,510 book snapshots, 25 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,329 | 0 | 17:23:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,364 | 2 | 17:23:03 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,364 | 0 | 17:23:09 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,181 | 0 | 17:23:51 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,774 | 0 | 17:23:07 |
| Anthropic announces its own chip before 2028? | $100 | 4,723 | 2 | 17:23:39 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,685 | 2 | 17:23:50 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,912 | 0 | 17:23:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 14,278 | 19 | 17:23:47 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
