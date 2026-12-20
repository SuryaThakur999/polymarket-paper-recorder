# Recorder status

Shift `20261220T0503-50583890356`, updated 2026-12-20 10:49:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 98,414 events, 6,288 book snapshots, 8 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 13,618 | 0 | 10:48:39 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 10,719 | 0 | 10:48:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 20,437 | 2 | 10:48:52 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 13,165 | 0 | 10:48:50 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,571 | 0 | 10:48:50 |
| Anthropic announces its own chip before 2028? | $100 | 7,710 | 4 | 10:48:41 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,015 | 0 | 10:48:44 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,077 | 2 | 10:48:38 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,102 | 0 | 10:47:59 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
