# Recorder status

Shift `20261209T2330-48431134819`, updated 2026-12-10 03:01:22 UTC. Paper only, public data, no keys, no orders.

This shift so far: 22,364 events, 3,856 book snapshots, 67 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,203 | 28 | 03:01:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 464 | 4 | 02:59:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,160 | 31 | 03:00:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,153 | 0 | 03:01:18 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,013 | 0 | 03:01:22 |
| Anthropic announces its own chip before 2028? | $100 | 3,109 | 2 | 03:00:56 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,109 | 0 | 03:01:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,173 | 0 | 02:36:29 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 980 | 2 | 02:59:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
