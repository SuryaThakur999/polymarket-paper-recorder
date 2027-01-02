# Recorder status

Shift `20270102T1222-53296697424`, updated 2027-01-02 18:08:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 56,024 events, 6,212 book snapshots, 25 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,532 | 0 | 18:07:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,533 | 2 | 18:07:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,878 | 0 | 18:07:16 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,044 | 0 | 18:07:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,257 | 0 | 18:07:53 |
| Anthropic announces its own chip before 2028? | $100 | 5,280 | 2 | 18:07:56 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 13,119 | 2 | 18:07:49 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,191 | 0 | 18:07:49 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 15,190 | 19 | 18:07:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
