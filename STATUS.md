# Recorder status

Shift `20270101T1327-53144932673`, updated 2027-01-01 17:28:38 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,130 events, 4,306 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,321 | 2 | 17:28:35 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,596 | 0 | 17:27:56 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,251 | 0 | 17:23:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 835 | 0 | 17:28:30 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,245 | 0 | 17:28:28 |
| Anthropic announces its own chip before 2028? | $100 | 16,177 | 0 | 17:28:24 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,751 | 0 | 17:28:37 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 627 | 6 | 17:28:04 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,327 | 0 | 17:28:20 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
