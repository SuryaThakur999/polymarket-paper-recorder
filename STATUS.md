# Recorder status

Shift `20261209T0645-48246245833`, updated 2026-12-09 09:15:50 UTC. Paper only, public data, no keys, no orders.

This shift so far: 28,394 events, 2,850 book snapshots, 26 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 641 | 0 | 09:15:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 487 | 0 | 09:15:40 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 895 | 2 | 09:15:12 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 11,525 | 14 | 09:15:34 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,203 | 0 | 09:15:25 |
| Anthropic announces its own chip before 2028? | $100 | 2,432 | 4 | 09:15:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,611 | 4 | 09:15:17 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,412 | 2 | 09:15:14 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,188 | 0 | 09:15:31 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
