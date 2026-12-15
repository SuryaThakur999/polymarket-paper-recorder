# Recorder status

Shift `20261215T0906-49504023560`, updated 2026-12-15 10:51:34 UTC. Paper only, public data, no keys, no orders.

This shift so far: 16,196 events, 1,942 book snapshots, 49 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,868 | 0 | 10:51:26 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,131 | 0 | 10:51:26 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 997 | 0 | 10:51:24 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 569 | 0 | 10:50:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,596 | 0 | 10:50:55 |
| Anthropic announces its own chip before 2028? | $100 | 1,195 | 1 | 10:51:21 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,118 | 48 | 10:51:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,292 | 0 | 10:51:12 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,430 | 0 | 10:51:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
