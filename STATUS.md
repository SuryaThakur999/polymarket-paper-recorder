# Recorder status

Shift `20261222T1229-51057532491`, updated 2026-12-22 15:30:23 UTC. Paper only, public data, no keys, no orders.

This shift so far: 61,649 events, 3,330 book snapshots, 41 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,593 | 0 | 15:30:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 10,435 | 0 | 15:30:20 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,550 | 0 | 15:30:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,966 | 32 | 15:29:54 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,042 | 0 | 15:30:22 |
| Anthropic announces its own chip before 2028? | $100 | 7,992 | 2 | 15:30:16 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 14,150 | 0 | 15:30:22 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,376 | 0 | 15:30:12 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,545 | 7 | 15:30:17 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
