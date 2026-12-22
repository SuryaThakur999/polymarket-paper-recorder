# Recorder status

Shift `20261222T1229-51057532491`, updated 2026-12-22 15:45:25 UTC. Paper only, public data, no keys, no orders.

This shift so far: 65,740 events, 3,600 book snapshots, 41 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,899 | 0 | 15:45:19 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 10,883 | 0 | 15:45:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,320 | 0 | 15:45:25 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,022 | 32 | 15:45:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,904 | 0 | 15:45:21 |
| Anthropic announces its own chip before 2028? | $100 | 8,533 | 2 | 15:45:25 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,092 | 0 | 15:45:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,410 | 0 | 15:42:47 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,677 | 7 | 15:45:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
