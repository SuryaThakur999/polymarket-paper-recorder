# Recorder status

Shift `20261208T0424-47986338655`, updated 2026-12-08 05:55:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 6,960 events, 1,646 book snapshots, 13 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 246 | 3 | 05:44:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 231 | 0 | 05:55:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 108 | 0 | 05:53:34 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 879 | 2 | 05:54:47 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,398 | 0 | 05:55:01 |
| Anthropic announces its own chip before 2028? | $100 | 859 | 0 | 05:55:05 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,386 | 4 | 05:54:58 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 128 | 0 | 05:34:54 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,725 | 4 | 05:54:47 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
