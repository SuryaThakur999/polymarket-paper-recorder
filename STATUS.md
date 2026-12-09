# Recorder status

Shift `20261209T0645-48246245833`, updated 2026-12-09 12:30:33 UTC. Paper only, public data, no keys, no orders.

This shift so far: 49,115 events, 6,332 book snapshots, 34 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,264 | 0 | 12:30:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,118 | 0 | 12:29:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,601 | 2 | 12:30:15 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 12,629 | 18 | 12:29:46 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,588 | 0 | 12:29:47 |
| Anthropic announces its own chip before 2028? | $100 | 5,568 | 4 | 12:30:25 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,897 | 8 | 12:29:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 9,498 | 2 | 12:30:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,952 | 0 | 12:30:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
