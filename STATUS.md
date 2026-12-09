# Recorder status

Shift `20261209T0645-48246245833`, updated 2026-12-09 08:45:45 UTC. Paper only, public data, no keys, no orders.

This shift so far: 24,271 events, 2,268 book snapshots, 20 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 579 | 0 | 08:44:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 402 | 0 | 08:44:50 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 711 | 2 | 08:45:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 11,292 | 14 | 08:45:18 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,214 | 0 | 08:45:42 |
| Anthropic announces its own chip before 2028? | $100 | 1,569 | 0 | 08:45:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,149 | 2 | 08:45:29 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,608 | 2 | 08:45:34 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,747 | 0 | 08:45:45 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
