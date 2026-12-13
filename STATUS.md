# Recorder status

Shift `20261213T0558-49074280997`, updated 2026-12-13 11:44:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 48,373 events, 6,250 book snapshots, 50 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,026 | 0 | 11:43:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,604 | 20 | 11:43:50 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,070 | 12 | 11:42:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,978 | 0 | 11:29:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 10,555 | 0 | 11:43:50 |
| Anthropic announces its own chip before 2028? | $100 | 7,008 | 11 | 11:43:57 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,955 | 3 | 11:44:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,592 | 0 | 11:43:31 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,585 | 4 | 11:43:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
