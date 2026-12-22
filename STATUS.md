# Recorder status

Shift `20261222T1229-51057532491`, updated 2026-12-22 16:15:32 UTC. Paper only, public data, no keys, no orders.

This shift so far: 74,071 events, 4,140 book snapshots, 41 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,499 | 0 | 16:14:44 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 12,668 | 0 | 16:15:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,760 | 0 | 16:15:31 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,184 | 32 | 16:15:18 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,793 | 0 | 16:15:31 |
| Anthropic announces its own chip before 2028? | $100 | 9,737 | 2 | 16:14:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,908 | 0 | 16:15:28 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,523 | 0 | 16:15:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,999 | 7 | 16:15:11 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
