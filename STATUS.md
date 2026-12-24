# Recorder status

Shift `20261223T2234-51454391220`, updated 2026-12-24 00:05:34 UTC. Paper only, public data, no keys, no orders.

This shift so far: 21,550 events, 1,642 book snapshots, 12 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,205 | 0 | 00:05:28 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,914 | 12 | 00:05:04 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,841 | 0 | 00:05:12 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 417 | 0 | 00:05:33 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,347 | 0 | 00:05:34 |
| Anthropic announces its own chip before 2028? | $100 | 3,027 | 0 | 00:05:17 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,533 | 0 | 00:04:40 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,085 | 0 | 00:05:34 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,182 | 0 | 00:05:30 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
