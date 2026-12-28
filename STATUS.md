# Recorder status

Shift `20261228T0612-52237484997`, updated 2026-12-28 10:28:44 UTC. Paper only, public data, no keys, no orders.

This shift so far: 64,497 events, 4,738 book snapshots, 89 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,135 | 0 | 10:28:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,275 | 0 | 10:27:22 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,409 | 0 | 10:28:09 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,305 | 0 | 10:28:24 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,365 | 0 | 10:28:37 |
| Anthropic announces its own chip before 2028? | $100 | 25,513 | 22 | 10:28:43 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,646 | 65 | 10:28:38 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,838 | 0 | 10:28:23 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 13,011 | 2 | 10:28:40 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
