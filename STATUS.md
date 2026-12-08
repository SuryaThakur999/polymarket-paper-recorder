# Recorder status

Shift `20261208T0633-48003223451`, updated 2026-12-08 10:49:34 UTC. Paper only, public data, no keys, no orders.

This shift so far: 21,123 events, 4,666 book snapshots, 44 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 670 | 4 | 10:44:02 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 153 | 0 | 10:49:28 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 471 | 0 | 10:48:54 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,350 | 0 | 10:48:45 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,136 | 0 | 10:49:33 |
| Anthropic announces its own chip before 2028? | $100 | 2,011 | 2 | 10:49:22 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,209 | 11 | 10:49:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,351 | 8 | 10:49:18 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,772 | 19 | 10:49:29 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
