# Recorder status

Shift `20261209T0205-48210101490`, updated 2026-12-09 04:20:24 UTC. Paper only, public data, no keys, no orders.

This shift so far: 11,283 events, 2,438 book snapshots, 9 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 587 | 2 | 04:19:57 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 369 | 0 | 04:18:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 822 | 0 | 04:19:31 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 136 | 2 | 04:14:45 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,502 | 0 | 04:20:12 |
| Anthropic announces its own chip before 2028? | $100 | 1,565 | 2 | 04:20:22 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,840 | 0 | 04:20:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,157 | 3 | 04:19:21 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 305 | 0 | 04:19:38 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
