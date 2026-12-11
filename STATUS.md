# Recorder status

Shift `20261211T0840-48746988222`, updated 2026-12-11 13:56:46 UTC. Paper only, public data, no keys, no orders.

This shift so far: 29,162 events, 5,720 book snapshots, 32 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,498 | 0 | 13:56:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,288 | 14 | 13:56:12 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,030 | 6 | 13:56:26 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,112 | 4 | 13:56:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,039 | 0 | 13:56:15 |
| Anthropic announces its own chip before 2028? | $100 | 5,057 | 0 | 13:55:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,520 | 0 | 13:56:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,769 | 2 | 13:56:42 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,849 | 6 | 13:56:43 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
