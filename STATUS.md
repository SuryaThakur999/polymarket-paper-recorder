# Recorder status

Shift `20270101T1951-53190705683`, updated 2027-01-02 00:08:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 41,147 events, 4,598 book snapshots, 9 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,337 | 0 | 00:08:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,042 | 0 | 00:07:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,269 | 0 | 00:08:12 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,663 | 0 | 00:08:04 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,503 | 0 | 00:08:06 |
| Anthropic announces its own chip before 2028? | $100 | 6,990 | 0 | 00:08:10 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,474 | 2 | 00:08:13 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,360 | 0 | 00:08:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,509 | 7 | 00:08:10 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
