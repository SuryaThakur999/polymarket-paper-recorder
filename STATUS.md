# Recorder status

Shift `20261209T2330-48431134819`, updated 2026-12-10 00:00:54 UTC. Paper only, public data, no keys, no orders.

This shift so far: 2,793 events, 558 book snapshots, 9 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 394 | 0 | 00:00:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 37 | 2 | 00:00:02 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 96 | 7 | 00:00:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 153 | 0 | 23:59:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 553 | 0 | 00:00:50 |
| Anthropic announces its own chip before 2028? | $100 | 406 | 0 | 00:00:40 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 121 | 0 | 00:00:46 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 972 | 0 | 00:00:34 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 61 | 0 | 00:00:29 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
