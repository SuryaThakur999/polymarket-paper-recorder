# Recorder status

Shift `20261220T1017-50612393494`, updated 2026-12-20 13:49:02 UTC. Paper only, public data, no keys, no orders.

This shift so far: 65,906 events, 3,856 book snapshots, 7 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,794 | 5 | 13:48:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,823 | 0 | 13:48:56 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,271 | 0 | 13:49:02 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,419 | 0 | 13:49:00 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,347 | 2 | 13:48:38 |
| Anthropic announces its own chip before 2028? | $100 | 5,446 | 0 | 13:49:02 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,530 | 0 | 13:49:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,748 | 0 | 13:49:03 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,528 | 0 | 13:49:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
