# Recorder status

Shift `20261222T1229-51057532491`, updated 2026-12-22 17:00:39 UTC. Paper only, public data, no keys, no orders.

This shift so far: 86,123 events, 4,932 book snapshots, 41 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,319 | 0 | 17:00:30 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 14,982 | 0 | 17:00:32 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 15,155 | 0 | 17:00:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,345 | 32 | 17:00:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 9,376 | 0 | 17:00:38 |
| Anthropic announces its own chip before 2028? | $100 | 11,739 | 2 | 17:00:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 17,694 | 0 | 17:00:28 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,023 | 0 | 17:00:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,490 | 7 | 17:00:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
