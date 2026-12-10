# Recorder status

Shift `20261210T1736-48606099410`, updated 2026-12-10 20:51:43 UTC. Paper only, public data, no keys, no orders.

This shift so far: 17,096 events, 3,520 book snapshots, 19 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 609 | 0 | 20:50:26 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 121 | 8 | 20:51:30 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,164 | 8 | 20:51:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,389 | 0 | 20:51:38 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,312 | 0 | 20:51:21 |
| Anthropic announces its own chip before 2028? | $100 | 2,181 | 0 | 20:51:41 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,809 | 3 | 20:51:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,305 | 0 | 20:50:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,206 | 0 | 20:50:56 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
