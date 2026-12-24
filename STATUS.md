# Recorder status

Shift `20261224T1744-51637061987`, updated 2026-12-24 21:00:41 UTC. Paper only, public data, no keys, no orders.

This shift so far: 38,618 events, 3,534 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 9,132 | 0 | 21:00:36 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,849 | 1 | 20:59:57 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,661 | 0 | 21:00:24 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,145 | 0 | 21:00:34 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,805 | 6 | 21:00:23 |
| Anthropic announces its own chip before 2028? | $100 | 7,762 | 0 | 21:00:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,509 | 0 | 21:00:38 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,869 | 0 | 20:59:14 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,886 | 0 | 21:00:33 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
