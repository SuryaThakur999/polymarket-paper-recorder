# Recorder status

Shift `20261213T2126-49166023585`, updated 2026-12-14 01:57:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,242 events, 4,862 book snapshots, 27 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,398 | 0 | 01:57:35 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,583 | 10 | 01:57:26 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,745 | 0 | 01:57:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 437 | 6 | 01:56:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,474 | 0 | 01:57:21 |
| Anthropic announces its own chip before 2028? | $100 | 2,881 | 4 | 01:56:21 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,171 | 0 | 01:57:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,845 | 0 | 01:49:18 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,708 | 7 | 01:57:32 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
