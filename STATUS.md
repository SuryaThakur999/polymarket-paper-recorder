# Recorder status

Shift `20261209T0645-48246245833`, updated 2026-12-09 12:16:21 UTC. Paper only, public data, no keys, no orders.

This shift so far: 47,392 events, 6,076 book snapshots, 30 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,181 | 0 | 12:15:53 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,064 | 0 | 12:15:53 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,448 | 2 | 12:16:09 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 12,613 | 18 | 12:14:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,488 | 0 | 12:16:19 |
| Anthropic announces its own chip before 2028? | $100 | 5,226 | 4 | 12:16:15 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,220 | 4 | 12:15:52 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 9,327 | 2 | 12:16:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,825 | 0 | 12:16:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
