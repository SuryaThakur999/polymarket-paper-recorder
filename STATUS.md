# Recorder status

Shift `20261224T0023-51472491972`, updated 2026-12-24 03:10:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 48,402 events, 2,994 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,100 | 0 | 03:10:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 11,588 | 1 | 03:09:51 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,554 | 0 | 03:10:02 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 965 | 2 | 03:09:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,341 | 0 | 03:09:57 |
| Anthropic announces its own chip before 2028? | $100 | 8,645 | 2 | 03:10:05 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,801 | 3 | 03:10:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 436 | 0 | 03:09:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,972 | 0 | 03:10:03 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
