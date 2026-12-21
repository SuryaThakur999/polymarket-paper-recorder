# Recorder status

Shift `20261221T0543-50737278785`, updated 2026-12-21 10:29:16 UTC. Paper only, public data, no keys, no orders.

This shift so far: 82,940 events, 5,200 book snapshots, 69 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 14,560 | 2 | 10:29:13 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 17,941 | 0 | 10:29:10 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,588 | 0 | 10:28:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,331 | 0 | 10:29:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,395 | 0 | 10:29:12 |
| Anthropic announces its own chip before 2028? | $100 | 6,095 | 66 | 10:29:14 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 16,601 | 0 | 10:29:12 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,641 | 0 | 10:28:49 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,788 | 1 | 10:28:48 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
