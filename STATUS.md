# Recorder status

Shift `20261217T0058-49946370310`, updated 2026-12-17 06:15:23 UTC. Paper only, public data, no keys, no orders.

This shift so far: 54,113 events, 5,710 book snapshots, 50 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,191 | 0 | 06:15:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,536 | 0 | 06:15:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,947 | 15 | 06:13:52 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,574 | 0 | 06:15:12 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,654 | 0 | 06:15:23 |
| Anthropic announces its own chip before 2028? | $100 | 5,035 | 0 | 06:15:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,846 | 33 | 06:15:22 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,377 | 0 | 06:14:52 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,953 | 2 | 06:15:04 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
