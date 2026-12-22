# Recorder status

Shift `20261222T1229-51057532491`, updated 2026-12-22 16:45:36 UTC. Paper only, public data, no keys, no orders.

This shift so far: 82,151 events, 4,662 book snapshots, 41 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,170 | 0 | 16:43:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 14,439 | 0 | 16:45:33 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,485 | 0 | 16:45:30 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,273 | 32 | 16:44:53 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,954 | 0 | 16:45:34 |
| Anthropic announces its own chip before 2028? | $100 | 10,897 | 2 | 16:45:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 16,738 | 0 | 16:45:29 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,843 | 0 | 16:45:36 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,352 | 7 | 16:45:30 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
