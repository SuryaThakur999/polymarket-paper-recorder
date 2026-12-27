# Recorder status

Shift `20261227T1659-52141427216`, updated 2026-12-27 22:31:11 UTC. Paper only, public data, no keys, no orders.

This shift so far: 87,498 events, 5,994 book snapshots, 182 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,480 | 0 | 22:30:51 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,180 | 0 | 22:29:20 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 20,969 | 0 | 22:30:55 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,506 | 1 | 22:31:03 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,958 | 0 | 22:31:03 |
| Anthropic announces its own chip before 2028? | $100 | 13,384 | 162 | 22:30:55 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 14,394 | 0 | 22:31:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,790 | 13 | 22:28:50 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 18,837 | 6 | 22:31:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
