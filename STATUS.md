# Recorder status

Shift `20261222T0724-50999752895`, updated 2026-12-22 10:25:30 UTC. Paper only, public data, no keys, no orders.

This shift so far: 53,794 events, 3,326 book snapshots, 27 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,862 | 0 | 10:25:22 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,685 | 0 | 10:25:30 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,519 | 0 | 10:25:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,685 | 0 | 10:25:17 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,236 | 0 | 10:25:25 |
| Anthropic announces its own chip before 2028? | $100 | 8,252 | 7 | 10:25:29 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 12,028 | 0 | 10:25:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 136 | 0 | 10:15:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,391 | 20 | 10:25:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
