# Recorder status

Shift `20261222T0724-50999752895`, updated 2026-12-22 12:41:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 96,423 events, 5,816 book snapshots, 101 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,827 | 0 | 12:40:52 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 16,510 | 0 | 12:40:39 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,835 | 0 | 12:41:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,435 | 74 | 12:40:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 10,059 | 0 | 12:40:58 |
| Anthropic announces its own chip before 2028? | $100 | 13,542 | 7 | 12:40:59 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 18,708 | 0 | 12:40:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,177 | 0 | 12:37:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,330 | 20 | 12:40:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
