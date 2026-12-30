# Recorder status

Shift `20261230T0002-52642038623`, updated 2026-12-30 03:48:47 UTC. Paper only, public data, no keys, no orders.

This shift so far: 35,666 events, 4,076 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,411 | 0 | 03:48:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 330 | 0 | 03:48:41 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,956 | 1 | 03:48:42 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,212 | 0 | 03:48:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 296 | 0 | 03:48:08 |
| Anthropic announces its own chip before 2028? | $100 | 13,531 | 0 | 03:48:42 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,423 | 2 | 03:48:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 914 | 0 | 03:47:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,593 | 37 | 03:48:45 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
