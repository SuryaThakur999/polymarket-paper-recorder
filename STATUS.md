# Recorder status

Shift `20261209T0645-48246245833`, updated 2026-12-09 07:00:27 UTC. Paper only, public data, no keys, no orders.

This shift so far: 2,959 events, 292 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 64 | 0 | 07:00:02 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 69 | 0 | 07:00:26 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 118 | 1 | 07:00:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 649 | 2 | 07:00:18 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,085 | 0 | 07:00:05 |
| Anthropic announces its own chip before 2028? | $100 | 224 | 0 | 07:00:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 361 | 2 | 07:00:24 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 126 | 0 | 07:00:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 263 | 0 | 07:00:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
