# Recorder status

Shift `20261226T0000-51867741793`, updated 2026-12-26 00:31:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 5,960 events, 558 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 54 | 0 | 00:31:03 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 25 | 0 | 00:21:57 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 923 | 0 | 00:31:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 133 | 0 | 00:30:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 468 | 0 | 00:30:59 |
| Anthropic announces its own chip before 2028? | $100 | 2,516 | 0 | 00:30:56 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 606 | 0 | 00:30:54 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 527 | 0 | 00:30:55 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 708 | 4 | 00:31:01 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
