# Recorder status

Shift `20261209T0645-48246245833`, updated 2026-12-09 11:31:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 43,542 events, 5,266 book snapshots, 30 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,020 | 0 | 11:29:44 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 902 | 0 | 11:30:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,063 | 2 | 11:30:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 12,446 | 18 | 11:30:49 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,958 | 0 | 11:31:13 |
| Anthropic announces its own chip before 2028? | $100 | 4,590 | 4 | 11:31:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,755 | 4 | 11:31:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,432 | 2 | 11:31:09 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,376 | 0 | 11:30:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
