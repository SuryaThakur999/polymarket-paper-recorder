# Recorder status

Shift `20261228T1849-52361851092`, updated 2026-12-29 00:05:41 UTC. Paper only, public data, no keys, no orders.

This shift so far: 59,004 events, 5,674 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,679 | 0 | 00:04:02 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,637 | 0 | 00:05:14 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,524 | 0 | 00:05:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,939 | 0 | 00:05:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,222 | 0 | 00:05:40 |
| Anthropic announces its own chip before 2028? | $100 | 18,591 | 4 | 00:05:42 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,128 | 0 | 00:05:29 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,367 | 0 | 00:05:30 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,918 | 0 | 00:05:27 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
