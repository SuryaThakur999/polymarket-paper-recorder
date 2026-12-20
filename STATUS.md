# Recorder status

Shift `20261220T0410-50579304690`, updated 2026-12-20 07:26:11 UTC. Paper only, public data, no keys, no orders.

This shift so far: 52,786 events, 3,520 book snapshots, 11 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,264 | 0 | 07:25:55 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,360 | 0 | 07:26:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,224 | 4 | 07:26:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,907 | 0 | 07:26:06 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,521 | 0 | 07:25:25 |
| Anthropic announces its own chip before 2028? | $100 | 4,017 | 4 | 07:25:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,734 | 0 | 07:25:58 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,389 | 2 | 07:25:55 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,370 | 1 | 07:26:11 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
