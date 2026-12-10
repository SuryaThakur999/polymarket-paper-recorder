# Recorder status

Shift `20261209T1859-48380363572`, updated 2026-12-10 00:00:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 33,057 events, 5,448 book snapshots, 49 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,602 | 0 | 23:59:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 637 | 18 | 00:00:03 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,739 | 14 | 00:00:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,484 | 13 | 23:59:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,759 | 0 | 00:00:01 |
| Anthropic announces its own chip before 2028? | $100 | 4,351 | 0 | 23:59:47 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,720 | 2 | 23:59:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,492 | 0 | 00:00:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,273 | 2 | 00:00:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
