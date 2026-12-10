# Recorder status

Shift `20261210T0929-48515022146`, updated 2026-12-10 11:44:53 UTC. Paper only, public data, no keys, no orders.

This shift so far: 24,463 events, 2,528 book snapshots, 44 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 307 | 0 | 11:44:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 233 | 0 | 11:41:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,476 | 30 | 11:44:51 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,915 | 3 | 11:44:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,905 | 0 | 11:44:53 |
| Anthropic announces its own chip before 2028? | $100 | 1,705 | 0 | 11:43:43 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,784 | 3 | 11:44:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 10,827 | 0 | 11:43:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,312 | 8 | 11:44:53 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
