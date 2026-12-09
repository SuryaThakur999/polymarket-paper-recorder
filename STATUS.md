# Recorder status

Shift `20261209T1055-48286104637`, updated 2026-12-09 14:56:26 UTC. Paper only, public data, no keys, no orders.

This shift so far: 22,431 events, 4,404 book snapshots, 49 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 828 | 0 | 14:55:56 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 851 | 0 | 14:55:56 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,107 | 0 | 14:56:14 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,722 | 9 | 14:56:00 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,177 | 0 | 14:56:25 |
| Anthropic announces its own chip before 2028? | $100 | 3,617 | 0 | 14:55:48 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,729 | 30 | 14:56:24 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,695 | 2 | 14:56:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,705 | 8 | 14:56:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
