# Recorder status

Shift `20261210T0418-48470941865`, updated 2026-12-10 09:04:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 26,933 events, 5,128 book snapshots, 17 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,360 | 2 | 09:03:55 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 453 | 1 | 09:02:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,389 | 2 | 09:03:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,905 | 10 | 09:03:38 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,622 | 0 | 09:03:52 |
| Anthropic announces its own chip before 2028? | $100 | 3,951 | 0 | 09:03:39 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,986 | 0 | 09:04:07 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 825 | 0 | 09:01:51 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,442 | 2 | 09:04:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
