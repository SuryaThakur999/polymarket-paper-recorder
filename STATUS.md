# Recorder status

Shift `20261228T1244-52297593826`, updated 2026-12-28 15:30:55 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,321 events, 3,054 book snapshots, 47 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,754 | 0 | 15:30:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,375 | 0 | 15:30:31 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,717 | 0 | 15:30:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,246 | 0 | 15:30:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 610 | 0 | 15:30:16 |
| Anthropic announces its own chip before 2028? | $100 | 15,800 | 29 | 15:30:40 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,831 | 16 | 15:30:48 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,292 | 0 | 15:30:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,696 | 2 | 15:30:55 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
