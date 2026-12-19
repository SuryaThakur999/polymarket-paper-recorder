# Recorder status

Shift `20261219T0515-50447771108`, updated 2026-12-19 09:31:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 75,242 events, 4,682 book snapshots, 2 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,649 | 0 | 09:31:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 13,156 | 0 | 09:31:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 20,511 | 0 | 09:31:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,631 | 2 | 09:30:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,680 | 0 | 09:31:03 |
| Anthropic announces its own chip before 2028? | $100 | 5,918 | 0 | 09:30:43 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,814 | 0 | 09:30:44 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,967 | 0 | 09:30:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,916 | 0 | 09:31:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
