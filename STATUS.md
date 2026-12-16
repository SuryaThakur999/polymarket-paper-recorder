# Recorder status

Shift `20261216T0045-49686400153`, updated 2026-12-16 01:00:53 UTC. Paper only, public data, no keys, no orders.

This shift so far: 1,585 events, 288 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 534 | 0 | 01:00:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 194 | 0 | 01:00:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 343 | 0 | 01:00:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 34 | 0 | 01:00:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 113 | 0 | 00:59:40 |
| Anthropic announces its own chip before 2028? | $100 | 169 | 0 | 01:00:30 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 60 | 6 | 01:00:10 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 15 | 0 | 00:57:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 123 | 0 | 01:00:38 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
