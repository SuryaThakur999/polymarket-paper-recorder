# Recorder status

Shift `20261209T0645-48246245833`, updated 2026-12-09 11:01:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 41,281 events, 4,726 book snapshots, 30 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 919 | 0 | 11:00:05 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 815 | 0 | 11:00:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,845 | 2 | 11:00:40 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 12,319 | 18 | 11:00:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,610 | 0 | 11:01:00 |
| Anthropic announces its own chip before 2028? | $100 | 4,184 | 4 | 11:00:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,394 | 4 | 11:00:58 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,085 | 2 | 11:00:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,110 | 0 | 11:00:16 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
