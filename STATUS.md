# Recorder status

Shift `20270101T1341-53146489494`, updated 2027-01-01 19:27:08 UTC. Paper only, public data, no keys, no orders.

This shift so far: 54,148 events, 6,202 book snapshots, 14 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,808 | 2 | 19:26:38 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,711 | 0 | 19:26:31 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,209 | 0 | 19:26:18 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,252 | 0 | 19:26:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,465 | 0 | 19:26:50 |
| Anthropic announces its own chip before 2028? | $100 | 18,569 | 4 | 19:26:51 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,757 | 0 | 19:26:50 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,753 | 8 | 19:25:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,624 | 0 | 19:26:49 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
