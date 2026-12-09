# Recorder status

Shift `20261209T0204-48210091170`, updated 2026-12-09 06:20:30 UTC. Paper only, public data, no keys, no orders.

This shift so far: 24,480 events, 4,618 book snapshots, 29 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,120 | 2 | 06:19:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 726 | 0 | 06:20:29 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,646 | 0 | 06:19:35 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 446 | 2 | 06:19:01 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,511 | 0 | 06:20:30 |
| Anthropic announces its own chip before 2028? | $100 | 2,991 | 2 | 06:20:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,910 | 16 | 06:20:13 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,499 | 7 | 06:19:38 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,631 | 0 | 06:20:29 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
