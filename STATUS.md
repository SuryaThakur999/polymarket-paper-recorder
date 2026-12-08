# Recorder status

Shift `20261208T1745-48122166332`, updated 2026-12-08 23:31:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 35,151 events, 6,216 book snapshots, 61 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 861 | 0 | 23:30:56 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,247 | 0 | 23:30:57 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,092 | 10 | 23:30:35 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 6,731 | 21 | 23:29:42 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,299 | 10 | 23:30:30 |
| Anthropic announces its own chip before 2028? | $100 | 4,846 | 0 | 23:30:16 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,291 | 0 | 23:30:49 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,827 | 14 | 23:30:28 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,957 | 6 | 23:30:47 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
