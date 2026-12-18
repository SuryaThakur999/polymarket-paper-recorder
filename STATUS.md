# Recorder status

Shift `20261217T1945-50141794402`, updated 2026-12-18 00:31:23 UTC. Paper only, public data, no keys, no orders.

This shift so far: 52,440 events, 5,232 book snapshots, 34 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,874 | 0 | 00:31:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,231 | 0 | 00:30:58 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,960 | 0 | 00:31:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,038 | 18 | 00:31:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,390 | 0 | 00:31:18 |
| Anthropic announces its own chip before 2028? | $100 | 3,402 | 0 | 00:31:22 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,093 | 0 | 00:31:08 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,988 | 0 | 00:31:22 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,465 | 16 | 00:31:01 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
