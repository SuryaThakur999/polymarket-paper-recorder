# Recorder status

Shift `20261231T1226-52964305908`, updated 2026-12-31 17:27:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 81,666 events, 5,446 book snapshots, 95 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,102 | 0 | 17:27:13 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 23,987 | 3 | 17:27:34 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,012 | 5 | 17:27:19 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,622 | 0 | 17:27:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,630 | 0 | 17:27:16 |
| Anthropic announces its own chip before 2028? | $100 | 16,364 | 0 | 17:27:32 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 14,733 | 81 | 17:27:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,565 | 0 | 17:27:25 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,653 | 6 | 17:27:35 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
