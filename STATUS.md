# Recorder status

Shift `20261215T0906-49504023560`, updated 2026-12-15 13:52:08 UTC. Paper only, public data, no keys, no orders.

This shift so far: 48,092 events, 5,228 book snapshots, 85 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 10,265 | 0 | 13:52:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,047 | 0 | 13:52:08 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,660 | 0 | 13:51:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,225 | 3 | 13:51:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,854 | 0 | 13:52:07 |
| Anthropic announces its own chip before 2028? | $100 | 4,266 | 1 | 13:51:50 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,657 | 81 | 13:51:49 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,892 | 0 | 13:51:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,226 | 0 | 13:51:46 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
