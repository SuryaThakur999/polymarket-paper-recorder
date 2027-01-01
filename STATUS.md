# Recorder status

Shift `20270101T1327-53144932673`, updated 2027-01-01 14:28:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 8,639 events, 1,100 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 804 | 2 | 14:28:02 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 242 | 0 | 14:28:09 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 367 | 0 | 14:27:36 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 182 | 0 | 14:27:57 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 453 | 0 | 14:27:35 |
| Anthropic announces its own chip before 2028? | $100 | 3,122 | 0 | 14:28:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 820 | 0 | 14:27:58 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 164 | 0 | 14:26:57 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,485 | 0 | 14:27:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
