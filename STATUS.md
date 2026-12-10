# Recorder status

Shift `20261210T0851-48508623101`, updated 2026-12-10 13:37:24 UTC. Paper only, public data, no keys, no orders.

This shift so far: 46,826 events, 5,200 book snapshots, 70 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 687 | 0 | 13:37:04 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 473 | 0 | 13:31:14 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,317 | 30 | 13:35:51 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 11,776 | 4 | 13:37:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,350 | 0 | 13:36:57 |
| Anthropic announces its own chip before 2028? | $100 | 3,233 | 0 | 13:36:30 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,237 | 28 | 13:37:22 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,903 | 0 | 13:36:19 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,850 | 8 | 13:36:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
