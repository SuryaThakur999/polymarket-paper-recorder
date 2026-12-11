# Recorder status

Shift `20261211T1401-48797847304`, updated 2026-12-11 19:17:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 36,514 events, 5,702 book snapshots, 32 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,301 | 0 | 19:16:59 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,408 | 0 | 19:16:30 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,618 | 6 | 19:17:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,261 | 0 | 19:16:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,032 | 0 | 19:17:12 |
| Anthropic announces its own chip before 2028? | $100 | 4,535 | 0 | 19:17:10 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,396 | 6 | 19:17:02 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,963 | 2 | 19:16:32 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,000 | 18 | 19:17:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
