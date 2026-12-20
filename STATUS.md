# Recorder status

Shift `20261220T0410-50579304690`, updated 2026-12-20 09:55:42 UTC. Paper only, public data, no keys, no orders.

This shift so far: 95,075 events, 6,202 book snapshots, 11 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 13,550 | 0 | 09:55:28 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 10,179 | 0 | 09:55:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 20,443 | 4 | 09:55:31 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 10,111 | 0 | 09:55:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,541 | 0 | 09:55:25 |
| Anthropic announces its own chip before 2028? | $100 | 7,363 | 4 | 09:55:18 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,893 | 0 | 09:55:29 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,723 | 2 | 09:54:56 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,272 | 1 | 09:55:31 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
