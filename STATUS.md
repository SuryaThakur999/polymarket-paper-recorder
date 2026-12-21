# Recorder status

Shift `20261220T1920-50668824986`, updated 2026-12-21 00:21:48 UTC. Paper only, public data, no keys, no orders.

This shift so far: 83,275 events, 5,454 book snapshots, 81 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 14,526 | 0 | 00:21:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,346 | 0 | 00:21:48 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,915 | 2 | 00:21:40 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,255 | 7 | 00:21:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,528 | 2 | 00:21:21 |
| Anthropic announces its own chip before 2028? | $100 | 7,669 | 68 | 00:21:48 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 17,863 | 0 | 00:21:48 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 9,248 | 2 | 00:21:31 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,931 | 0 | 00:21:49 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
