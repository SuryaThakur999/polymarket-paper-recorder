# Recorder status

Shift `20261223T1115-51318408411`, updated 2026-12-23 12:31:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 21,796 events, 1,374 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,313 | 0 | 12:30:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,633 | 0 | 12:30:24 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,780 | 0 | 12:30:51 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 988 | 0 | 12:30:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,178 | 0 | 12:31:04 |
| Anthropic announces its own chip before 2028? | $100 | 1,645 | 0 | 12:31:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,577 | 0 | 12:30:43 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 53 | 0 | 12:19:22 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,629 | 6 | 12:30:56 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
