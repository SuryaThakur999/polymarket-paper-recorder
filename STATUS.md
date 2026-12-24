# Recorder status

Shift `20261224T0023-51472491972`, updated 2026-12-24 03:55:15 UTC. Paper only, public data, no keys, no orders.

This shift so far: 57,360 events, 3,804 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,607 | 0 | 03:55:14 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 11,965 | 1 | 03:54:53 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,628 | 0 | 03:55:14 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,206 | 2 | 03:54:47 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,736 | 0 | 03:54:09 |
| Anthropic announces its own chip before 2028? | $100 | 10,343 | 2 | 03:55:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,758 | 3 | 03:55:10 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 574 | 0 | 03:55:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,543 | 0 | 03:55:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
