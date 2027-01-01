# Recorder status

Shift `20270101T1341-53146489494`, updated 2027-01-01 16:57:28 UTC. Paper only, public data, no keys, no orders.

This shift so far: 32,296 events, 3,530 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,941 | 2 | 16:57:12 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,470 | 0 | 16:56:12 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,058 | 0 | 16:57:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 650 | 0 | 16:57:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,769 | 0 | 16:57:10 |
| Anthropic announces its own chip before 2028? | $100 | 13,841 | 0 | 16:57:26 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,351 | 0 | 16:57:28 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 450 | 0 | 16:56:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,766 | 0 | 16:57:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
