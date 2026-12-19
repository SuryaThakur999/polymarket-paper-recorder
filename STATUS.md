# Recorder status

Shift `20261219T0515-50447771108`, updated 2026-12-19 09:16:06 UTC. Paper only, public data, no keys, no orders.

This shift so far: 70,321 events, 4,412 book snapshots, 2 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,064 | 0 | 09:15:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 12,391 | 0 | 09:16:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 18,706 | 0 | 09:16:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,580 | 2 | 09:15:19 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,497 | 0 | 09:16:05 |
| Anthropic announces its own chip before 2028? | $100 | 5,693 | 0 | 09:15:55 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,578 | 0 | 09:15:44 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,688 | 0 | 09:15:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,124 | 0 | 09:15:45 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
