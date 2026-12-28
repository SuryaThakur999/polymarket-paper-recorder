# Recorder status

Shift `20261228T0639-52241159282`, updated 2026-12-28 12:25:27 UTC. Paper only, public data, no keys, no orders.

This shift so far: 94,274 events, 6,282 book snapshots, 59 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,112 | 0 | 12:25:22 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,039 | 0 | 12:24:12 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 19,618 | 0 | 12:25:16 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,521 | 0 | 12:25:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,686 | 0 | 12:24:32 |
| Anthropic announces its own chip before 2028? | $100 | 34,971 | 7 | 12:25:24 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,438 | 46 | 12:25:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,592 | 0 | 12:25:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 15,297 | 6 | 12:25:07 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
