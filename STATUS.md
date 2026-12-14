# Recorder status

Shift `20261214T1729-49348386925`, updated 2026-12-14 20:00:29 UTC. Paper only, public data, no keys, no orders.

This shift so far: 15,129 events, 2,740 book snapshots, 28 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,348 | 0 | 19:59:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 643 | 2 | 20:00:04 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,885 | 0 | 19:59:22 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 592 | 0 | 19:59:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,066 | 0 | 19:59:43 |
| Anthropic announces its own chip before 2028? | $100 | 1,849 | 0 | 20:00:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,568 | 24 | 20:00:28 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,536 | 2 | 20:00:26 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,642 | 0 | 20:00:26 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
