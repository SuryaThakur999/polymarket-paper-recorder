# Recorder status

Shift `20261212T2000-49019502572`, updated 2026-12-12 23:15:49 UTC. Paper only, public data, no keys, no orders.

This shift so far: 45,833 events, 3,552 book snapshots, 34 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,727 | 0 | 23:15:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,871 | 0 | 23:15:12 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,566 | 0 | 23:15:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,219 | 0 | 23:14:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,350 | 0 | 23:15:47 |
| Anthropic announces its own chip before 2028? | $100 | 4,734 | 0 | 23:15:49 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,023 | 8 | 23:15:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,954 | 2 | 23:15:48 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,391 | 24 | 23:15:49 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
