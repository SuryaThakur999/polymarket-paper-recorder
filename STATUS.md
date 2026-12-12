# Recorder status

Shift `20261212T0309-48923402015`, updated 2026-12-12 07:09:53 UTC. Paper only, public data, no keys, no orders.

This shift so far: 36,250 events, 4,328 book snapshots, 11 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,387 | 2 | 07:09:46 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,557 | 0 | 07:09:50 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,325 | 0 | 07:09:53 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,399 | 2 | 07:09:49 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,317 | 0 | 07:09:38 |
| Anthropic announces its own chip before 2028? | $100 | 3,586 | 0 | 07:08:44 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,682 | 7 | 07:09:44 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,044 | 0 | 07:09:44 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,953 | 0 | 07:09:36 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
