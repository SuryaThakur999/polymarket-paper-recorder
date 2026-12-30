# Recorder status

Shift `20261230T0002-52642038623`, updated 2026-12-30 03:03:38 UTC. Paper only, public data, no keys, no orders.

This shift so far: 29,241 events, 3,266 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,959 | 0 | 03:03:27 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 302 | 0 | 03:02:12 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,327 | 1 | 03:03:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,057 | 0 | 03:02:46 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 272 | 0 | 03:00:35 |
| Anthropic announces its own chip before 2028? | $100 | 10,947 | 0 | 03:03:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,573 | 2 | 03:03:38 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 850 | 0 | 03:03:21 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,957 | 37 | 03:03:35 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
