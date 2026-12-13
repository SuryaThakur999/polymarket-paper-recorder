# Recorder status

Shift `20261212T2000-49019502572`, updated 2026-12-13 00:00:57 UTC. Paper only, public data, no keys, no orders.

This shift so far: 58,465 events, 4,370 book snapshots, 50 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,560 | 0 | 00:00:56 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,245 | 0 | 00:00:54 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,863 | 0 | 00:00:55 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,437 | 0 | 00:00:38 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,012 | 0 | 00:00:51 |
| Anthropic announces its own chip before 2028? | $100 | 5,862 | 0 | 00:00:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,666 | 16 | 00:00:32 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,795 | 2 | 00:00:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,025 | 32 | 00:00:46 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
