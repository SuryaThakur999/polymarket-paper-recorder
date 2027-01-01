# Recorder status

Shift `20270101T1341-53146489494`, updated 2027-01-01 14:57:06 UTC. Paper only, public data, no keys, no orders.

This shift so far: 12,358 events, 1,370 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 901 | 2 | 14:56:26 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 226 | 0 | 14:55:19 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 514 | 0 | 14:57:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 258 | 0 | 14:56:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 578 | 0 | 14:56:55 |
| Anthropic announces its own chip before 2028? | $100 | 5,151 | 0 | 14:57:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,298 | 0 | 14:57:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 190 | 0 | 14:56:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,242 | 0 | 14:57:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
