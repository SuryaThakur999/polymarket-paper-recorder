# Recorder status

Shift `20261230T0002-52642031424`, updated 2026-12-30 04:49:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 44,314 events, 5,138 book snapshots, 39 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,024 | 0 | 04:48:56 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 426 | 0 | 04:47:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,777 | 1 | 04:48:52 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,450 | 0 | 04:48:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 529 | 0 | 04:48:44 |
| Anthropic announces its own chip before 2028? | $100 | 15,985 | 0 | 04:48:38 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,510 | 2 | 04:48:52 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,190 | 0 | 04:48:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,423 | 36 | 04:49:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
