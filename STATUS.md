# Recorder status

Shift `20261228T0612-52237484997`, updated 2026-12-28 11:44:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 89,684 events, 6,124 book snapshots, 89 trades, 4 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,079 | 0 | 11:43:57 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,971 | 0 | 11:44:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 16,666 | 0 | 11:43:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,177 | 0 | 11:43:57 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,720 | 0 | 11:43:47 |
| Anthropic announces its own chip before 2028? | $100 | 33,973 | 22 | 11:44:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,297 | 65 | 11:43:58 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,351 | 0 | 11:44:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 15,450 | 2 | 11:43:58 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
