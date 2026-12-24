# Recorder status

Shift `20261224T0023-51472491972`, updated 2026-12-24 03:25:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 51,205 events, 3,264 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,731 | 0 | 03:24:16 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 11,708 | 1 | 03:24:52 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,061 | 0 | 03:25:08 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,056 | 2 | 03:24:33 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,533 | 0 | 03:25:10 |
| Anthropic announces its own chip before 2028? | $100 | 9,211 | 2 | 03:25:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,308 | 3 | 03:25:08 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 467 | 0 | 03:24:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,130 | 0 | 03:25:01 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
