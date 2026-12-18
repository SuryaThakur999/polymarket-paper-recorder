# Recorder status

Shift `20261217T1945-50141794402`, updated 2026-12-18 00:01:18 UTC. Paper only, public data, no keys, no orders.

This shift so far: 48,170 events, 4,692 book snapshots, 34 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,398 | 0 | 00:01:15 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,898 | 0 | 00:00:54 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,121 | 0 | 00:00:42 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,475 | 18 | 00:00:51 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,184 | 0 | 00:00:50 |
| Anthropic announces its own chip before 2028? | $100 | 3,050 | 0 | 00:01:13 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,583 | 0 | 00:01:18 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,255 | 0 | 00:01:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,208 | 16 | 00:01:14 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
