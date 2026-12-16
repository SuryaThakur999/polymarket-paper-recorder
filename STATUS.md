# Recorder status

Shift `20261216T0045-49686400153`, updated 2026-12-16 01:15:55 UTC. Paper only, public data, no keys, no orders.

This shift so far: 3,920 events, 564 book snapshots, 14 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,387 | 0 | 01:15:47 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 376 | 0 | 01:15:44 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 682 | 0 | 01:15:55 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 208 | 0 | 01:15:42 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 469 | 0 | 01:15:54 |
| Anthropic announces its own chip before 2028? | $100 | 372 | 0 | 01:15:54 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 172 | 14 | 01:15:27 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 45 | 0 | 01:14:12 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 209 | 0 | 01:15:39 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
