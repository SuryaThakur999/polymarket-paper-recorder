# Recorder status

Shift `20261211T1857-48853001028`, updated 2026-12-11 23:13:33 UTC. Paper only, public data, no keys, no orders.

This shift so far: 35,372 events, 4,600 book snapshots, 10 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,605 | 4 | 23:13:31 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,031 | 4 | 23:13:32 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,739 | 0 | 23:13:32 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,450 | 0 | 23:11:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,991 | 0 | 23:13:32 |
| Anthropic announces its own chip before 2028? | $100 | 6,124 | 0 | 23:13:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,564 | 0 | 23:13:24 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,153 | 2 | 23:13:31 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,715 | 0 | 23:13:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
