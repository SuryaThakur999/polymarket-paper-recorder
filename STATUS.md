# Recorder status

Shift `20261224T0023-51472491972`, updated 2026-12-24 02:40:02 UTC. Paper only, public data, no keys, no orders.

This shift so far: 41,975 events, 2,454 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,212 | 0 | 02:39:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 11,488 | 1 | 02:39:50 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,224 | 0 | 02:39:47 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 791 | 2 | 02:39:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,785 | 0 | 02:39:58 |
| Anthropic announces its own chip before 2028? | $100 | 6,959 | 2 | 02:40:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,544 | 3 | 02:39:58 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 302 | 0 | 02:37:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,670 | 0 | 02:39:54 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
