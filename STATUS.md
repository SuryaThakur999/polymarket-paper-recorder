# Recorder status

Shift `20261208T0633-48003223451`, updated 2026-12-08 11:49:43 UTC. Paper only, public data, no keys, no orders.

This shift so far: 26,263 events, 5,826 book snapshots, 52 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 826 | 4 | 11:48:56 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 290 | 0 | 11:49:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,746 | 0 | 11:49:42 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,838 | 8 | 11:47:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,902 | 0 | 11:49:23 |
| Anthropic announces its own chip before 2028? | $100 | 2,689 | 2 | 11:49:18 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,943 | 11 | 11:49:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,908 | 8 | 11:47:52 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,121 | 19 | 11:49:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
