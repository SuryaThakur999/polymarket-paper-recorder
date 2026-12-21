# Recorder status

Shift `20261221T0454-50731252972`, updated 2026-12-21 09:10:20 UTC. Paper only, public data, no keys, no orders.

This shift so far: 77,457 events, 4,700 book snapshots, 71 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 13,928 | 2 | 09:10:13 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 18,152 | 0 | 09:10:15 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,511 | 0 | 09:10:18 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,637 | 0 | 09:09:30 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,246 | 0 | 09:10:16 |
| Anthropic announces its own chip before 2028? | $100 | 6,096 | 67 | 09:10:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,820 | 0 | 09:10:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,944 | 0 | 09:10:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,124 | 2 | 09:09:49 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
