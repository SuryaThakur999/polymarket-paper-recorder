# Recorder status

Shift `20261210T0851-48508623101`, updated 2026-12-10 11:06:59 UTC. Paper only, public data, no keys, no orders.

This shift so far: 20,800 events, 2,482 book snapshots, 34 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 321 | 0 | 11:05:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 225 | 0 | 11:02:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,778 | 30 | 11:06:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,469 | 4 | 11:06:58 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,993 | 0 | 11:06:38 |
| Anthropic announces its own chip before 2028? | $100 | 1,678 | 0 | 11:06:55 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,419 | 0 | 11:06:46 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,717 | 0 | 11:06:18 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,200 | 0 | 11:06:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
