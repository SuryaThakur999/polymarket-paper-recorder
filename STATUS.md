# Recorder status

Shift `20261211T1401-48797847304`, updated 2026-12-11 19:02:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 34,658 events, 5,432 book snapshots, 32 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,196 | 0 | 19:01:58 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,273 | 0 | 19:02:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,438 | 6 | 19:01:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,096 | 0 | 19:00:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,359 | 0 | 19:02:05 |
| Anthropic announces its own chip before 2028? | $100 | 4,295 | 0 | 19:02:08 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,286 | 6 | 19:02:10 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,793 | 2 | 19:01:50 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,922 | 18 | 19:01:28 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
