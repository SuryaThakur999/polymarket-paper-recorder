# Recorder status

Shift `20261220T0410-50579309428`, updated 2026-12-20 09:41:41 UTC. Paper only, public data, no keys, no orders.

This shift so far: 91,172 events, 5,986 book snapshots, 11 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 12,844 | 0 | 09:41:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 9,642 | 0 | 09:41:38 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 19,977 | 4 | 09:41:41 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 9,501 | 0 | 09:41:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,069 | 0 | 09:41:35 |
| Anthropic announces its own chip before 2028? | $100 | 7,101 | 4 | 09:41:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,435 | 0 | 09:41:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,563 | 2 | 09:41:36 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,040 | 1 | 09:41:28 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
