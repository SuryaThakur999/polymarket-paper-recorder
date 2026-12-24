# Recorder status

Shift `20261224T0023-51472491972`, updated 2026-12-24 04:55:25 UTC. Paper only, public data, no keys, no orders.

This shift so far: 73,686 events, 4,884 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,007 | 0 | 04:55:25 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 15,844 | 1 | 04:55:21 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,885 | 0 | 04:55:22 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,536 | 2 | 04:55:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,139 | 0 | 04:54:59 |
| Anthropic announces its own chip before 2028? | $100 | 12,672 | 2 | 04:55:21 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 13,228 | 3 | 04:55:25 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 642 | 0 | 04:54:33 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,733 | 0 | 04:55:21 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
