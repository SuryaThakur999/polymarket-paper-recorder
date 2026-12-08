# Recorder status

Shift `20261207T2314-47942416821`, updated 2026-12-08 05:00:06 UTC. Paper only, public data, no keys, no orders.

This shift so far: 41,488 events, 6,224 book snapshots, 32 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 444 | 6 | 04:59:27 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 183 | 0 | 04:59:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,918 | 0 | 04:56:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,248 | 4 | 04:57:09 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,084 | 0 | 04:59:24 |
| Anthropic announces its own chip before 2028? | $100 | 2,981 | 6 | 04:59:32 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,160 | 2 | 04:59:32 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 698 | 0 | 04:59:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 18,772 | 14 | 04:59:53 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
