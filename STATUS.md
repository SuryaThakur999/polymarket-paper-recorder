# Recorder status

Shift `20261231T0319-52892965437`, updated 2026-12-31 07:36:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 48,627 events, 4,616 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,731 | 1 | 07:36:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,495 | 0 | 07:31:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,144 | 0 | 07:36:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,777 | 0 | 07:35:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,433 | 0 | 07:36:00 |
| Anthropic announces its own chip before 2028? | $100 | 13,077 | 0 | 07:36:08 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,939 | 0 | 07:36:12 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,171 | 0 | 07:36:12 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,864 | 39 | 07:36:12 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
