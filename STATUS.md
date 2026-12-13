# Recorder status

Shift `20261213T0558-49074280997`, updated 2026-12-13 10:44:51 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,271 events, 5,188 book snapshots, 50 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,387 | 0 | 10:43:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,119 | 20 | 10:43:03 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,611 | 12 | 10:44:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,968 | 0 | 10:34:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,983 | 0 | 10:44:48 |
| Anthropic announces its own chip before 2028? | $100 | 6,425 | 11 | 10:43:56 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,266 | 3 | 10:44:37 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,708 | 0 | 10:43:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,804 | 4 | 10:44:26 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
