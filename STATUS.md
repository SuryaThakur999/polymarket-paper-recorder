# Recorder status

Shift `20261214T0713-49233423723`, updated 2026-12-14 12:14:49 UTC. Paper only, public data, no keys, no orders.

This shift so far: 25,270 events, 5,570 book snapshots, 16 trades, 5 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,905 | 0 | 12:14:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,227 | 14 | 12:14:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,748 | 0 | 12:14:48 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,272 | 0 | 12:14:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,756 | 0 | 12:13:21 |
| Anthropic announces its own chip before 2028? | $100 | 3,835 | 2 | 12:14:40 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,258 | 0 | 12:13:57 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,123 | 0 | 12:12:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,146 | 0 | 12:14:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
