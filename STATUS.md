# Recorder status

Shift `20261217T1945-50141794402`, updated 2026-12-18 00:46:25 UTC. Paper only, public data, no keys, no orders.

This shift so far: 55,020 events, 5,484 book snapshots, 34 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,162 | 0 | 00:45:46 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,354 | 0 | 00:46:14 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,381 | 0 | 00:45:36 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,088 | 18 | 00:46:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,544 | 0 | 00:46:25 |
| Anthropic announces its own chip before 2028? | $100 | 3,600 | 0 | 00:46:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,337 | 0 | 00:46:19 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 13,000 | 0 | 00:46:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,554 | 16 | 00:46:13 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
