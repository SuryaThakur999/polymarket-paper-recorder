# Recorder status

Shift `20261217T1945-50141794402`, updated 2026-12-18 01:01:28 UTC. Paper only, public data, no keys, no orders.

This shift so far: 58,278 events, 5,754 book snapshots, 34 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,402 | 0 | 01:01:04 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,524 | 0 | 01:01:27 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,994 | 0 | 01:01:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,145 | 18 | 01:01:04 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,720 | 0 | 01:00:40 |
| Anthropic announces its own chip before 2028? | $100 | 3,828 | 0 | 01:01:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,746 | 0 | 01:01:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 14,189 | 0 | 01:01:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,730 | 16 | 01:01:12 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
