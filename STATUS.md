# Recorder status

Shift `20261231T2356-53058625598`, updated 2027-01-01 00:12:42 UTC. Paper only, public data, no keys, no orders.

This shift so far: 2,956 events, 300 book snapshots, 32 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 114 | 0 | 00:12:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 384 | 0 | 00:12:20 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 160 | 0 | 00:12:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 99 | 0 | 00:12:29 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 100 | 0 | 00:12:39 |
| Anthropic announces its own chip before 2028? | $100 | 1,068 | 0 | 00:12:40 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 135 | 0 | 00:12:25 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 159 | 0 | 00:12:25 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 737 | 32 | 00:12:41 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
