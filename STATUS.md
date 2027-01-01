# Recorder status

Shift `20261231T2356-53058625598`, updated 2027-01-01 04:58:32 UTC. Paper only, public data, no keys, no orders.

This shift so far: 55,330 events, 5,406 book snapshots, 44 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,628 | 0 | 04:57:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,135 | 0 | 04:58:32 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,056 | 2 | 04:58:15 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,810 | 0 | 04:58:24 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,987 | 0 | 04:51:35 |
| Anthropic announces its own chip before 2028? | $100 | 13,393 | 0 | 04:58:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,927 | 2 | 04:58:03 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,506 | 0 | 04:53:38 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,888 | 40 | 04:58:20 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
