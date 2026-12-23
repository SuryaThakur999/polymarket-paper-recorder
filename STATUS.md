# Recorder status

Shift `20261223T1115-51318408411`, updated 2026-12-23 16:31:44 UTC. Paper only, public data, no keys, no orders.

This shift so far: 77,258 events, 5,762 book snapshots, 50 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,345 | 0 | 16:31:44 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 14,187 | 0 | 16:31:08 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,042 | 0 | 16:31:44 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,743 | 4 | 16:31:37 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,395 | 0 | 16:31:37 |
| Anthropic announces its own chip before 2028? | $100 | 8,348 | 26 | 16:31:44 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 18,620 | 14 | 16:31:41 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,970 | 0 | 16:31:44 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,608 | 6 | 16:31:35 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
