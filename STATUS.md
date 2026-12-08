# Recorder status

Shift `20261208T0633-48003223451`, updated 2026-12-08 08:04:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 6,920 events, 1,640 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 426 | 1 | 08:03:30 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 83 | 0 | 07:56:45 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 134 | 0 | 08:04:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 825 | 0 | 08:03:56 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,621 | 0 | 08:04:05 |
| Anthropic announces its own chip before 2028? | $100 | 622 | 0 | 08:04:02 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,481 | 3 | 08:04:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 547 | 0 | 08:02:20 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 181 | 1 | 08:04:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
