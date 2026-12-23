# Recorder status

Shift `20261223T1115-51318418396`, updated 2026-12-23 15:31:29 UTC. Paper only, public data, no keys, no orders.

This shift so far: 64,121 events, 4,656 book snapshots, 40 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,109 | 0 | 15:31:26 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 12,138 | 0 | 15:30:56 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,573 | 0 | 15:31:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,384 | 4 | 15:31:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,503 | 0 | 15:31:26 |
| Anthropic announces its own chip before 2028? | $100 | 6,698 | 26 | 15:31:29 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,307 | 4 | 15:31:26 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 876 | 0 | 15:31:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,533 | 6 | 15:31:13 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
