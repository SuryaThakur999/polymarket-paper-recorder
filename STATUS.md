# Recorder status

Shift `20261219T1027-50476225600`, updated 2026-12-19 11:42:58 UTC. Paper only, public data, no keys, no orders.

This shift so far: 17,687 events, 1,384 book snapshots, 16 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,598 | 2 | 11:42:55 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,610 | 2 | 11:42:02 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,567 | 0 | 11:42:49 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 461 | 2 | 11:42:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 839 | 0 | 11:42:40 |
| Anthropic announces its own chip before 2028? | $100 | 2,207 | 0 | 11:42:57 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,255 | 6 | 11:42:54 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,206 | 4 | 11:42:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,944 | 0 | 11:42:56 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
