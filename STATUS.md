# Recorder status

Shift `20261223T0205-51224540124`, updated 2026-12-23 03:05:51 UTC. Paper only, public data, no keys, no orders.

This shift so far: 14,240 events, 1,100 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 795 | 0 | 03:05:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,761 | 5 | 03:05:45 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,143 | 0 | 03:05:51 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 780 | 0 | 03:05:33 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,479 | 0 | 03:05:49 |
| Anthropic announces its own chip before 2028? | $100 | 3,366 | 2 | 03:05:48 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 818 | 0 | 03:05:48 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 298 | 0 | 03:05:42 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 800 | 0 | 03:05:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
