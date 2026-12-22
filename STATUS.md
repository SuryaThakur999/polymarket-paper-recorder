# Recorder status

Shift `20261222T0724-50999752895`, updated 2026-12-22 10:55:36 UTC. Paper only, public data, no keys, no orders.

This shift so far: 62,271 events, 3,904 book snapshots, 36 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,364 | 0 | 10:53:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 9,825 | 0 | 10:55:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,481 | 0 | 10:55:30 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,236 | 9 | 10:55:24 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,211 | 0 | 10:55:35 |
| Anthropic announces its own chip before 2028? | $100 | 9,157 | 7 | 10:55:33 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 13,918 | 0 | 10:55:36 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 248 | 0 | 10:55:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,831 | 20 | 10:55:35 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
