# Recorder status

Shift `20261225T1715-51820260075`, updated 2026-12-25 20:01:26 UTC. Paper only, public data, no keys, no orders.

This shift so far: 39,243 events, 2,970 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,424 | 0 | 20:01:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 53 | 0 | 19:59:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,374 | 0 | 20:01:18 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 911 | 0 | 20:01:01 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,419 | 0 | 20:01:20 |
| Anthropic announces its own chip before 2028? | $100 | 12,071 | 0 | 20:01:25 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,089 | 0 | 20:01:24 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,899 | 0 | 20:01:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,003 | 2 | 20:01:17 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
