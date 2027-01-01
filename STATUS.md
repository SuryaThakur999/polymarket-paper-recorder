# Recorder status

Shift `20261231T2357-53058631063`, updated 2027-01-01 05:42:56 UTC. Paper only, public data, no keys, no orders.

This shift so far: 62,027 events, 6,222 book snapshots, 50 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,219 | 0 | 05:42:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,414 | 0 | 05:34:27 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,323 | 2 | 05:42:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,918 | 0 | 05:42:02 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,149 | 0 | 05:42:41 |
| Anthropic announces its own chip before 2028? | $100 | 15,467 | 0 | 05:42:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,921 | 8 | 05:42:28 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,798 | 0 | 05:42:26 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,818 | 40 | 05:42:27 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
