# Recorder status

Shift `20261222T0724-50999752895`, updated 2026-12-22 11:55:50 UTC. Paper only, public data, no keys, no orders.

This shift so far: 80,545 events, 4,994 book snapshots, 46 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,115 | 0 | 11:55:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 13,308 | 0 | 11:55:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,708 | 0 | 11:55:46 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,981 | 19 | 11:55:43 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,838 | 0 | 11:55:50 |
| Anthropic announces its own chip before 2028? | $100 | 11,370 | 7 | 11:55:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 16,861 | 0 | 11:55:49 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 739 | 0 | 11:55:16 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,627 | 20 | 11:55:43 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
