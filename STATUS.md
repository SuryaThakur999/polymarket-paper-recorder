# Recorder status

Shift `20261220T0503-50583890356`, updated 2026-12-20 07:04:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 32,866 events, 2,184 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,350 | 0 | 07:04:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,652 | 0 | 07:04:03 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,466 | 2 | 07:04:09 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,971 | 0 | 07:04:00 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,516 | 0 | 07:03:58 |
| Anthropic announces its own chip before 2028? | $100 | 2,426 | 4 | 07:04:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,902 | 0 | 07:04:08 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,271 | 2 | 07:03:23 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,312 | 0 | 07:04:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
