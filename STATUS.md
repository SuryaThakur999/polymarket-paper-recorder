# Recorder status

Shift `20261230T0002-52642038623`, updated 2026-12-30 04:33:56 UTC. Paper only, public data, no keys, no orders.

This shift so far: 41,999 events, 4,868 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,854 | 0 | 04:33:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 402 | 0 | 04:31:56 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,584 | 1 | 04:33:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,407 | 0 | 04:33:12 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 436 | 0 | 04:33:45 |
| Anthropic announces its own chip before 2028? | $100 | 15,421 | 0 | 04:33:52 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,643 | 2 | 04:33:55 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,061 | 0 | 04:33:39 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,191 | 37 | 04:33:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
