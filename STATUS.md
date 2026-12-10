# Recorder status

Shift `20261209T2330-48431134819`, updated 2026-12-10 01:01:02 UTC. Paper only, public data, no keys, no orders.

This shift so far: 8,789 events, 1,640 book snapshots, 10 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,151 | 0 | 01:00:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 159 | 3 | 01:01:02 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 333 | 7 | 01:00:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,249 | 0 | 01:00:58 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,184 | 0 | 01:01:01 |
| Anthropic announces its own chip before 2028? | $100 | 1,200 | 0 | 01:01:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 385 | 0 | 01:00:41 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,814 | 0 | 01:01:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 314 | 0 | 01:00:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
