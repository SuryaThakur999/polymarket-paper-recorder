# Recorder status

Shift `20261231T2357-53058631063`, updated 2027-01-01 01:43:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 17,248 events, 1,930 book snapshots, 42 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,133 | 0 | 01:42:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,627 | 0 | 01:42:57 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,257 | 0 | 01:42:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 764 | 0 | 01:42:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 692 | 0 | 01:42:26 |
| Anthropic announces its own chip before 2028? | $100 | 4,309 | 0 | 01:42:57 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,979 | 2 | 01:42:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 793 | 0 | 01:42:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,694 | 40 | 01:42:54 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
