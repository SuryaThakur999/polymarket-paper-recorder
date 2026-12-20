# Recorder status

Shift `20261220T0410-50579309428`, updated 2026-12-20 08:11:24 UTC. Paper only, public data, no keys, no orders.

This shift so far: 65,078 events, 4,330 book snapshots, 11 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 10,174 | 0 | 08:10:59 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,909 | 0 | 08:10:59 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,910 | 4 | 08:11:18 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,374 | 0 | 08:11:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,489 | 0 | 08:11:23 |
| Anthropic announces its own chip before 2028? | $100 | 4,926 | 4 | 08:11:15 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,413 | 0 | 08:11:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,957 | 2 | 08:11:21 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,926 | 1 | 08:10:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
