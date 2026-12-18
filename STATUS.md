# Recorder status

Shift `20261218T1040-50278094991`, updated 2026-12-18 16:11:36 UTC. Paper only, public data, no keys, no orders.

This shift so far: 79,722 events, 6,034 book snapshots, 37 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,931 | 0 | 16:11:09 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,543 | 0 | 16:09:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 24,175 | 2 | 16:11:36 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,862 | 0 | 16:11:11 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,150 | 4 | 16:10:39 |
| Anthropic announces its own chip before 2028? | $100 | 4,866 | 2 | 16:11:15 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,502 | 22 | 16:11:24 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 9,832 | 0 | 16:11:14 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,861 | 7 | 16:11:30 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
