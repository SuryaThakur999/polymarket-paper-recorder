# Recorder status

Shift `20261230T0002-52642038623`, updated 2026-12-30 04:03:50 UTC. Paper only, public data, no keys, no orders.

This shift so far: 37,607 events, 4,346 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,484 | 0 | 04:02:54 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 354 | 0 | 04:02:44 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,123 | 1 | 04:03:42 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,256 | 0 | 04:03:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 318 | 0 | 03:57:42 |
| Anthropic announces its own chip before 2028? | $100 | 14,196 | 0 | 04:03:44 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,170 | 2 | 04:03:50 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 949 | 0 | 04:03:39 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,757 | 37 | 04:03:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
