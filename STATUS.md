# Recorder status

Shift `20261212T0309-48923402015`, updated 2026-12-12 08:25:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 48,134 events, 5,660 book snapshots, 11 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,651 | 2 | 08:24:56 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,849 | 0 | 08:24:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 19,271 | 0 | 08:25:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,651 | 2 | 08:24:19 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,562 | 0 | 08:24:59 |
| Anthropic announces its own chip before 2028? | $100 | 4,581 | 0 | 08:25:02 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,264 | 7 | 08:24:13 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,830 | 0 | 08:24:48 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,475 | 0 | 08:25:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
