# Recorder status

Shift `20261224T1744-51637061987`, updated 2026-12-24 22:30:56 UTC. Paper only, public data, no keys, no orders.

This shift so far: 60,220 events, 5,136 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 15,843 | 0 | 22:30:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,338 | 1 | 22:29:45 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,217 | 0 | 22:30:49 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,642 | 0 | 22:30:26 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,101 | 6 | 22:26:12 |
| Anthropic announces its own chip before 2028? | $100 | 12,274 | 0 | 22:30:51 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,772 | 0 | 22:30:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,599 | 0 | 22:30:56 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,435 | 0 | 22:30:45 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
