# Recorder status

Shift `20261224T0023-51472491972`, updated 2026-12-24 00:54:43 UTC. Paper only, public data, no keys, no orders.

This shift so far: 9,942 events, 560 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 529 | 0 | 00:53:58 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,325 | 1 | 00:54:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,426 | 0 | 00:54:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 235 | 0 | 00:54:39 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 534 | 0 | 00:54:40 |
| Anthropic announces its own chip before 2028? | $100 | 1,431 | 2 | 00:54:24 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 901 | 1 | 00:54:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 91 | 0 | 00:53:30 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 470 | 0 | 00:54:33 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
