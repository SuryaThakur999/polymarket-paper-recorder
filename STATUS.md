# Recorder status

Shift `20261210T1302-48551748298`, updated 2026-12-10 18:47:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,099 events, 6,268 book snapshots, 59 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 994 | 0 | 18:47:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 784 | 16 | 18:31:03 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,428 | 6 | 18:47:09 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 9,467 | 0 | 18:45:18 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,225 | 0 | 18:46:47 |
| Anthropic announces its own chip before 2028? | $100 | 3,505 | 0 | 18:47:18 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,759 | 25 | 18:46:27 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,130 | 12 | 18:47:14 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,807 | 0 | 18:47:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
