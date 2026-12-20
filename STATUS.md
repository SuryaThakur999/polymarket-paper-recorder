# Recorder status

Shift `20261220T0503-50583890356`, updated 2026-12-20 09:49:39 UTC. Paper only, public data, no keys, no orders.

This shift so far: 79,630 events, 5,226 book snapshots, 8 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,046 | 0 | 09:49:35 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 8,836 | 0 | 09:49:39 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 17,027 | 2 | 09:49:32 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 9,673 | 0 | 09:49:39 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,576 | 0 | 09:49:31 |
| Anthropic announces its own chip before 2028? | $100 | 6,039 | 4 | 09:49:14 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 12,906 | 0 | 09:49:29 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,130 | 2 | 09:49:26 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,397 | 0 | 09:48:58 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
