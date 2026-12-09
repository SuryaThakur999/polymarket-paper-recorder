# Recorder status

Shift `20261208T2145-48168778642`, updated 2026-12-09 01:31:15 UTC. Paper only, public data, no keys, no orders.

This shift so far: 20,780 events, 4,085 book snapshots, 43 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 513 | 0 | 01:31:03 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 817 | 0 | 01:30:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,327 | 10 | 01:30:55 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,677 | 18 | 01:29:17 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,754 | 5 | 01:31:12 |
| Anthropic announces its own chip before 2028? | $100 | 3,132 | 0 | 01:31:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,552 | 0 | 01:30:56 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,305 | 8 | 01:31:14 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,703 | 2 | 01:30:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
