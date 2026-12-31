# Recorder status

Shift `20261230T2125-52843134715`, updated 2026-12-31 01:57:48 UTC. Paper only, public data, no keys, no orders.

This shift so far: 45,185 events, 4,904 book snapshots, 32 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,242 | 2 | 01:57:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 528 | 5 | 01:57:48 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,780 | 2 | 01:57:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,214 | 0 | 01:57:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,846 | 0 | 01:57:47 |
| Anthropic announces its own chip before 2028? | $100 | 17,487 | 2 | 01:57:42 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,466 | 0 | 01:57:32 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,452 | 0 | 01:57:29 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,170 | 21 | 01:57:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
