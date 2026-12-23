# Recorder status

Shift `20261223T0205-51224540124`, updated 2026-12-23 06:06:27 UTC. Paper only, public data, no keys, no orders.

This shift so far: 58,065 events, 4,326 book snapshots, 12 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,614 | 0 | 06:06:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 12,720 | 5 | 06:06:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,381 | 0 | 06:06:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 6,797 | 5 | 06:06:07 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,211 | 0 | 06:06:20 |
| Anthropic announces its own chip before 2028? | $100 | 10,852 | 2 | 06:06:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,754 | 0 | 06:06:13 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,141 | 0 | 06:06:03 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,595 | 0 | 06:06:12 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
