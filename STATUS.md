# Recorder status

Shift `20261219T1027-50476229926`, updated 2026-12-19 13:58:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 49,356 events, 3,802 book snapshots, 22 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,340 | 2 | 13:58:32 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,509 | 2 | 13:58:33 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,151 | 0 | 13:58:35 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,031 | 2 | 13:58:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,826 | 0 | 13:58:33 |
| Anthropic announces its own chip before 2028? | $100 | 5,145 | 0 | 13:58:30 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,967 | 6 | 13:57:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,975 | 4 | 13:58:36 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,412 | 6 | 13:58:36 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
