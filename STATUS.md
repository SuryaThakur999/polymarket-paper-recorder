# Recorder status

Shift `20261219T0515-50447771108`, updated 2026-12-19 09:01:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 66,144 events, 4,106 book snapshots, 2 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 10,441 | 0 | 09:01:02 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 11,823 | 0 | 09:00:54 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 16,932 | 0 | 09:00:52 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,526 | 2 | 09:00:58 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,366 | 0 | 09:01:01 |
| Anthropic announces its own chip before 2028? | $100 | 5,452 | 0 | 09:00:59 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,429 | 0 | 09:01:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,434 | 0 | 09:01:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,741 | 0 | 09:00:47 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
