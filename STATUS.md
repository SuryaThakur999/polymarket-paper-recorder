# Recorder status

Shift `20261228T0612-52237484997`, updated 2026-12-28 11:13:52 UTC. Paper only, public data, no keys, no orders.

This shift so far: 76,615 events, 5,584 book snapshots, 89 trades, 4 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,142 | 0 | 11:13:44 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,565 | 0 | 11:13:20 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,264 | 0 | 11:13:52 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,815 | 0 | 11:13:48 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,599 | 0 | 11:13:52 |
| Anthropic announces its own chip before 2028? | $100 | 30,425 | 22 | 11:13:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,347 | 65 | 11:13:49 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,149 | 0 | 11:13:42 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 14,309 | 2 | 11:13:33 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
