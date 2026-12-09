# Recorder status

Shift `20261209T0645-48246245833`, updated 2026-12-09 10:16:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 37,477 events, 3,934 book snapshots, 29 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 836 | 0 | 10:14:59 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 698 | 0 | 10:14:59 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,552 | 2 | 10:15:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 12,018 | 17 | 10:15:49 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,128 | 0 | 10:15:47 |
| Anthropic announces its own chip before 2028? | $100 | 3,614 | 4 | 10:15:38 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,617 | 4 | 10:16:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,314 | 2 | 10:15:51 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,700 | 0 | 10:14:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
