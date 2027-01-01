# Recorder status

Shift `20261231T2356-53058625598`, updated 2027-01-01 02:28:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 26,799 events, 2,722 book snapshots, 42 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,245 | 0 | 02:28:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,987 | 0 | 02:26:12 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,127 | 0 | 02:27:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,335 | 0 | 02:27:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,152 | 0 | 02:28:00 |
| Anthropic announces its own chip before 2028? | $100 | 7,387 | 0 | 02:27:45 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,101 | 2 | 02:28:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,025 | 0 | 02:27:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,440 | 40 | 02:28:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
