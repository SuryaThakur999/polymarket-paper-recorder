# Recorder status

Shift `20261209T0449-48231293134`, updated 2026-12-09 10:19:56 UTC. Paper only, public data, no keys, no orders.

This shift so far: 53,530 events, 6,022 book snapshots, 48 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,309 | 1 | 10:19:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,066 | 0 | 10:19:48 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,345 | 2 | 10:19:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 12,874 | 18 | 10:18:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 10,780 | 0 | 10:19:51 |
| Anthropic announces its own chip before 2028? | $100 | 5,232 | 4 | 10:19:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,568 | 18 | 10:19:55 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 9,012 | 5 | 10:18:43 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,344 | 0 | 10:19:39 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
