# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-01 22:29:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 7,475 events, 830 book snapshots, 3 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 690 | 0 | 22:28:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,872 | 0 | 22:29:10 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 384 | 0 | 22:29:05 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 152 | 0 | 22:28:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 516 | 0 | 22:28:37 |
| Anthropic announces its own chip before 2028? | $100 | 1,267 | 0 | 22:29:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,108 | 0 | 22:29:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 525 | 0 | 22:28:55 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 961 | 3 | 22:29:03 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
