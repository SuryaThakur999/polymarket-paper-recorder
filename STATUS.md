# Recorder status

Shift `20261214T1730-49348375978`, updated 2026-12-14 22:00:56 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,884 events, 4,888 book snapshots, 62 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,010 | 0 | 22:00:26 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,386 | 2 | 21:57:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,111 | 0 | 21:58:33 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 989 | 0 | 22:00:02 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,047 | 0 | 22:00:22 |
| Anthropic announces its own chip before 2028? | $100 | 3,784 | 0 | 22:00:38 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,836 | 55 | 22:00:56 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,268 | 2 | 21:57:27 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,453 | 3 | 22:00:38 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
