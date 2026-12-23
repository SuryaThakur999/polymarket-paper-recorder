# Recorder status

Shift `20261223T0205-51224540124`, updated 2026-12-23 04:06:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 28,068 events, 2,180 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,060 | 0 | 04:05:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,905 | 5 | 04:05:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,627 | 0 | 04:06:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,107 | 0 | 04:06:01 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,085 | 0 | 04:06:01 |
| Anthropic announces its own chip before 2028? | $100 | 5,868 | 2 | 04:05:39 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,235 | 0 | 04:05:45 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 778 | 0 | 04:01:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,405 | 0 | 04:05:35 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
