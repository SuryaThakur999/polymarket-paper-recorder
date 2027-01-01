# Recorder status

Shift `20270101T1327-53144932673`, updated 2027-01-01 17:58:42 UTC. Paper only, public data, no keys, no orders.

This shift so far: 44,581 events, 4,848 book snapshots, 10 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,483 | 2 | 17:58:22 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,892 | 0 | 17:56:45 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,372 | 0 | 17:58:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 905 | 0 | 17:58:38 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,631 | 0 | 17:58:39 |
| Anthropic announces its own chip before 2028? | $100 | 17,079 | 2 | 17:58:17 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,573 | 0 | 17:58:40 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,042 | 6 | 17:58:16 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,604 | 0 | 17:58:34 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
