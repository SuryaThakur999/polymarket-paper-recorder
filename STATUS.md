# Recorder status

Shift `20261221T0454-50731252972`, updated 2026-12-21 09:55:29 UTC. Paper only, public data, no keys, no orders.

This shift so far: 90,704 events, 5,510 book snapshots, 71 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 15,843 | 2 | 09:55:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 20,545 | 0 | 09:55:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,699 | 0 | 09:55:20 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,214 | 0 | 09:54:53 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,820 | 0 | 09:55:05 |
| Anthropic announces its own chip before 2028? | $100 | 6,721 | 67 | 09:55:16 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 17,860 | 0 | 09:55:29 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,018 | 0 | 09:55:08 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,984 | 2 | 09:55:28 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
