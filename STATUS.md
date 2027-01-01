# Recorder status

Shift `20270101T0722-53106309445`, updated 2027-01-01 12:08:49 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,909 events, 5,178 book snapshots, 64 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,789 | 0 | 12:08:46 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,458 | 2 | 12:07:53 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,757 | 0 | 12:08:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,061 | 0 | 12:08:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,259 | 0 | 12:08:16 |
| Anthropic announces its own chip before 2028? | $100 | 13,826 | 7 | 12:08:43 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,868 | 17 | 12:08:48 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,532 | 17 | 12:07:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,359 | 21 | 12:08:48 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
