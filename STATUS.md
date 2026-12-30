# Recorder status

Shift `20261230T0002-52642031424`, updated 2026-12-30 04:33:59 UTC. Paper only, public data, no keys, no orders.

This shift so far: 41,987 events, 4,868 book snapshots, 39 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,854 | 0 | 04:33:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 402 | 0 | 04:31:56 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,584 | 1 | 04:33:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,404 | 0 | 04:33:12 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 436 | 0 | 04:33:45 |
| Anthropic announces its own chip before 2028? | $100 | 15,408 | 0 | 04:33:59 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,646 | 2 | 04:33:58 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,061 | 0 | 04:33:39 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,192 | 36 | 04:33:59 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
