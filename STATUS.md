# Recorder status

Shift `20261211T0317-48704584278`, updated 2026-12-11 08:02:51 UTC. Paper only, public data, no keys, no orders.

This shift so far: 37,357 events, 5,220 book snapshots, 20 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,708 | 1 | 08:02:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,235 | 0 | 08:02:41 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,513 | 0 | 08:01:33 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,905 | 4 | 08:02:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,618 | 0 | 08:02:40 |
| Anthropic announces its own chip before 2028? | $100 | 8,076 | 0 | 08:02:30 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,568 | 0 | 08:02:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,971 | 15 | 08:02:34 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,763 | 0 | 08:02:48 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
