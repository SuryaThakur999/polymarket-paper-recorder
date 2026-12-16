# Recorder status

Shift `20261216T0045-49686391000`, updated 2026-12-16 04:01:18 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,392 events, 3,570 book snapshots, 61 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,328 | 0 | 04:00:47 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,467 | 0 | 04:01:11 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,950 | 0 | 04:01:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,223 | 0 | 04:01:10 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,203 | 0 | 04:01:18 |
| Anthropic announces its own chip before 2028? | $100 | 2,520 | 6 | 04:01:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,090 | 55 | 04:01:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,610 | 0 | 04:00:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,001 | 0 | 04:00:59 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
