# Recorder status

Shift `20261217T1945-50141794402`, updated 2026-12-18 01:16:30 UTC. Paper only, public data, no keys, no orders.

This shift so far: 60,450 events, 6,024 book snapshots, 34 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,628 | 0 | 01:16:23 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,693 | 0 | 01:16:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,593 | 0 | 01:15:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,189 | 18 | 01:15:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,822 | 0 | 01:16:20 |
| Anthropic announces its own chip before 2028? | $100 | 3,977 | 0 | 01:16:20 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,936 | 0 | 01:16:16 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 14,758 | 0 | 01:16:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,854 | 16 | 01:16:10 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
