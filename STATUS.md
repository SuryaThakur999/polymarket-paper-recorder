# Recorder status

Shift `20261214T0713-49233423723`, updated 2026-12-14 11:59:46 UTC. Paper only, public data, no keys, no orders.

This shift so far: 24,057 events, 5,300 book snapshots, 16 trades, 5 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,587 | 0 | 11:59:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,212 | 14 | 11:57:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,574 | 0 | 11:59:22 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,213 | 0 | 11:59:46 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,665 | 0 | 11:59:21 |
| Anthropic announces its own chip before 2028? | $100 | 3,621 | 2 | 11:59:41 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,056 | 0 | 11:59:35 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,050 | 0 | 11:56:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,079 | 0 | 11:59:36 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
