# Recorder status

Shift `20261220T0503-50583890356`, updated 2026-12-20 10:19:44 UTC. Paper only, public data, no keys, no orders.

This shift so far: 87,803 events, 5,766 book snapshots, 8 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 12,198 | 0 | 10:19:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 9,796 | 0 | 10:19:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 18,291 | 2 | 10:19:40 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 11,323 | 0 | 10:19:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,448 | 0 | 10:19:40 |
| Anthropic announces its own chip before 2028? | $100 | 6,799 | 4 | 10:19:43 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 13,698 | 0 | 10:19:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,529 | 2 | 10:19:43 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,721 | 0 | 10:19:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
