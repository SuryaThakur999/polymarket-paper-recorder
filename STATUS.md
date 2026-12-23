# Recorder status

Shift `20261223T1115-51318408411`, updated 2026-12-23 15:46:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 66,580 events, 4,944 book snapshots, 40 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,184 | 0 | 15:46:32 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 12,634 | 0 | 15:46:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,969 | 0 | 15:46:22 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,444 | 4 | 15:46:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,618 | 0 | 15:46:35 |
| Anthropic announces its own chip before 2028? | $100 | 6,996 | 26 | 15:46:28 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,724 | 4 | 15:46:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,279 | 0 | 15:46:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,732 | 6 | 15:46:35 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
