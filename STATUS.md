# Recorder status

Shift `20261217T0058-49946370310`, updated 2026-12-17 04:45:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 38,386 events, 4,104 book snapshots, 46 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,619 | 0 | 04:44:59 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,969 | 0 | 04:45:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,279 | 13 | 04:41:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,579 | 0 | 04:44:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,151 | 0 | 04:44:56 |
| Anthropic announces its own chip before 2028? | $100 | 3,483 | 0 | 04:45:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,898 | 33 | 04:45:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,076 | 0 | 04:44:52 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,332 | 0 | 04:45:03 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
