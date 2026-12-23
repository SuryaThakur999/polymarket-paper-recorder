# Recorder status

Shift `20261223T1115-51318418396`, updated 2026-12-23 12:00:45 UTC. Paper only, public data, no keys, no orders.

This shift so far: 14,940 events, 870 book snapshots, 6 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 517 | 0 | 12:00:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,608 | 0 | 12:00:44 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,584 | 0 | 12:00:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 742 | 0 | 12:00:44 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 722 | 0 | 12:00:38 |
| Anthropic announces its own chip before 2028? | $100 | 1,057 | 0 | 12:00:44 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,706 | 0 | 12:00:43 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 35 | 0 | 11:40:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 969 | 6 | 12:00:41 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
