# Recorder status

Shift `20261219T1027-50476229926`, updated 2026-12-19 11:43:11 UTC. Paper only, public data, no keys, no orders.

This shift so far: 17,682 events, 1,384 book snapshots, 16 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,600 | 2 | 11:43:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,609 | 2 | 11:42:02 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,567 | 0 | 11:42:49 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 461 | 2 | 11:42:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 842 | 0 | 11:43:07 |
| Anthropic announces its own chip before 2028? | $100 | 2,194 | 0 | 11:43:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,250 | 6 | 11:43:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,224 | 4 | 11:43:08 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,935 | 0 | 11:42:56 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
