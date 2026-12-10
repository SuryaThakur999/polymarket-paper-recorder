# Recorder status

Shift `20261210T1735-48606084869`, updated 2026-12-10 22:21:55 UTC. Paper only, public data, no keys, no orders.

This shift so far: 29,125 events, 5,146 book snapshots, 24 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 793 | 0 | 22:20:28 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 322 | 8 | 22:21:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,702 | 8 | 22:21:48 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,522 | 0 | 22:21:46 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,228 | 0 | 22:21:50 |
| Anthropic announces its own chip before 2028? | $100 | 3,310 | 0 | 22:21:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,588 | 5 | 22:21:49 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,996 | 3 | 22:21:52 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,664 | 0 | 22:21:32 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
