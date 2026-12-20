# Recorder status

Shift `20261220T0503-50583890356`, updated 2026-12-20 10:34:47 UTC. Paper only, public data, no keys, no orders.

This shift so far: 93,564 events, 6,036 book snapshots, 8 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 12,766 | 0 | 10:34:46 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 10,297 | 0 | 10:34:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 19,627 | 2 | 10:34:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 12,286 | 0 | 10:34:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,904 | 0 | 10:34:27 |
| Anthropic announces its own chip before 2028? | $100 | 7,324 | 4 | 10:34:47 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 14,502 | 0 | 10:34:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,907 | 2 | 10:34:47 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,953 | 0 | 10:34:45 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
