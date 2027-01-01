# Recorder status

Shift `20261231T2356-53058625598`, updated 2027-01-01 02:13:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 23,696 events, 2,452 book snapshots, 42 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,854 | 0 | 02:13:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,962 | 0 | 02:12:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,666 | 0 | 02:13:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,149 | 0 | 02:12:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 995 | 0 | 02:12:15 |
| Anthropic announces its own chip before 2028? | $100 | 6,159 | 0 | 02:13:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,740 | 2 | 02:13:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 944 | 0 | 02:12:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,227 | 40 | 02:13:01 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
