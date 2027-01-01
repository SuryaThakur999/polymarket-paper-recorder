# Recorder status

Shift `20270101T1327-53144937517`, updated 2027-01-01 16:58:24 UTC. Paper only, public data, no keys, no orders.

This shift so far: 33,835 events, 3,764 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,129 | 2 | 16:58:18 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,555 | 0 | 16:57:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,160 | 0 | 16:58:15 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 706 | 0 | 16:57:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,893 | 0 | 16:58:20 |
| Anthropic announces its own chip before 2028? | $100 | 14,251 | 0 | 16:58:14 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,539 | 0 | 16:58:24 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 472 | 0 | 16:56:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,130 | 0 | 16:58:13 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
