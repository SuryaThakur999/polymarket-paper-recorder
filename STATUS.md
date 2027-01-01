# Recorder status

Shift `20261231T2356-53058625598`, updated 2027-01-01 02:58:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 31,254 events, 3,262 book snapshots, 42 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,490 | 0 | 02:58:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,055 | 0 | 02:56:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,632 | 0 | 02:58:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,706 | 0 | 02:57:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,365 | 0 | 02:57:28 |
| Anthropic announces its own chip before 2028? | $100 | 8,364 | 0 | 02:58:08 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,597 | 2 | 02:58:03 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,220 | 0 | 02:58:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,825 | 40 | 02:58:10 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
