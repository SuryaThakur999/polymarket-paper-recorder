# Recorder status

Shift `20270102T1222-53296697424`, updated 2027-01-02 17:23:55 UTC. Paper only, public data, no keys, no orders.

This shift so far: 48,586 events, 5,420 book snapshots, 25 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,324 | 0 | 17:23:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,358 | 2 | 17:23:03 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,358 | 0 | 17:23:09 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,195 | 0 | 17:23:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,768 | 0 | 17:23:07 |
| Anthropic announces its own chip before 2028? | $100 | 4,722 | 2 | 17:23:39 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,683 | 2 | 17:23:55 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,908 | 0 | 17:23:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 14,270 | 19 | 17:23:47 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
