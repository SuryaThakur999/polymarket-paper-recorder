# Recorder status

Shift `20261217T1945-50141794402`, updated 2026-12-18 00:16:21 UTC. Paper only, public data, no keys, no orders.

This shift so far: 50,158 events, 4,962 book snapshots, 34 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,544 | 0 | 00:15:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,016 | 0 | 00:15:53 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,458 | 0 | 00:16:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,675 | 18 | 00:16:07 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,262 | 0 | 00:15:32 |
| Anthropic announces its own chip before 2028? | $100 | 3,229 | 0 | 00:16:19 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,877 | 0 | 00:16:08 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,747 | 0 | 00:16:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,350 | 16 | 00:16:10 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
