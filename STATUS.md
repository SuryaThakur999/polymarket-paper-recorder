# Recorder status

Shift `20261213T0558-49074280997`, updated 2026-12-13 09:14:36 UTC. Paper only, public data, no keys, no orders.

This shift so far: 33,514 events, 3,538 book snapshots, 38 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,628 | 0 | 09:14:18 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,577 | 20 | 09:14:21 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,933 | 0 | 09:14:13 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,829 | 0 | 09:10:43 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,519 | 0 | 09:14:33 |
| Anthropic announces its own chip before 2028? | $100 | 5,671 | 11 | 09:14:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,317 | 3 | 09:14:26 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,765 | 0 | 09:14:27 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,275 | 4 | 09:14:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
