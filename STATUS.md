# Recorder status

Shift `20261218T1040-50278094991`, updated 2026-12-18 13:56:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 52,485 events, 3,564 book snapshots, 2 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,894 | 0 | 13:56:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,395 | 0 | 13:55:50 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 15,520 | 2 | 13:56:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,029 | 0 | 13:55:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,796 | 0 | 13:55:24 |
| Anthropic announces its own chip before 2028? | $100 | 2,951 | 0 | 13:56:02 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,913 | 0 | 13:56:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,988 | 0 | 13:56:09 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,999 | 0 | 13:56:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
