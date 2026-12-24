# Recorder status

Shift `20261224T1744-51637069711`, updated 2026-12-24 20:00:36 UTC. Paper only, public data, no keys, no orders.

This shift so far: 26,536 events, 2,448 book snapshots, 1 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,631 | 0 | 20:00:26 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,655 | 1 | 19:59:49 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,149 | 0 | 20:00:18 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 887 | 0 | 20:00:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,778 | 0 | 20:00:18 |
| Anthropic announces its own chip before 2028? | $100 | 4,774 | 0 | 20:00:36 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,150 | 0 | 20:00:35 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,224 | 0 | 20:00:32 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,288 | 0 | 20:00:28 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
