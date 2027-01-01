# Recorder status

Shift `20270101T1327-53144932673`, updated 2027-01-01 18:28:47 UTC. Paper only, public data, no keys, no orders.

This shift so far: 48,837 events, 5,370 book snapshots, 10 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,648 | 2 | 18:28:13 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,190 | 0 | 18:26:17 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,049 | 0 | 18:28:35 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,039 | 0 | 18:28:38 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,944 | 0 | 18:28:40 |
| Anthropic announces its own chip before 2028? | $100 | 17,566 | 2 | 18:28:45 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,300 | 0 | 18:28:36 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,491 | 6 | 18:28:38 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,610 | 0 | 18:28:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
