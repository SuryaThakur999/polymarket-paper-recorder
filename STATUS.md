# Recorder status

Shift `20261220T0410-50579304690`, updated 2026-12-20 09:26:34 UTC. Paper only, public data, no keys, no orders.

This shift so far: 85,901 events, 5,680 book snapshots, 11 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 12,318 | 0 | 09:26:30 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 9,020 | 0 | 09:26:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 18,898 | 4 | 09:26:33 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,820 | 0 | 09:26:27 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,546 | 0 | 09:26:22 |
| Anthropic announces its own chip before 2028? | $100 | 6,686 | 4 | 09:26:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 14,581 | 0 | 09:26:31 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,215 | 2 | 09:26:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,820 | 1 | 09:26:34 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
