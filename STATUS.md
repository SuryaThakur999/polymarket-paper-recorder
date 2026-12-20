# Recorder status

Shift `20261220T0410-50579309428`, updated 2026-12-20 08:56:32 UTC. Paper only, public data, no keys, no orders.

This shift so far: 76,114 events, 5,140 book snapshots, 11 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,201 | 0 | 08:56:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,945 | 0 | 08:56:20 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 17,133 | 4 | 08:56:32 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,116 | 0 | 08:56:32 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,451 | 0 | 08:56:23 |
| Anthropic announces its own chip before 2028? | $100 | 5,917 | 4 | 08:56:30 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 13,356 | 0 | 08:56:32 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,558 | 2 | 08:55:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,437 | 1 | 08:56:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
