# Recorder status

Shift `20261209T1509-48332595290`, updated 2026-12-09 20:10:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,570 events, 5,514 book snapshots, 82 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,814 | 0 | 20:09:51 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,035 | 0 | 20:09:50 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,146 | 0 | 20:08:16 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,758 | 64 | 20:09:37 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,642 | 0 | 20:10:04 |
| Anthropic announces its own chip before 2028? | $100 | 5,169 | 0 | 20:10:12 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,618 | 12 | 20:09:52 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,137 | 0 | 20:10:06 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,251 | 6 | 20:09:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
