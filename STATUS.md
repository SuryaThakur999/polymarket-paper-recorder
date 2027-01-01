# Recorder status

Shift `20261231T2357-53058631063`, updated 2027-01-01 03:28:19 UTC. Paper only, public data, no keys, no orders.

This shift so far: 38,616 events, 3,822 book snapshots, 44 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,890 | 0 | 03:28:05 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,016 | 0 | 03:28:12 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,180 | 2 | 03:28:12 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,173 | 0 | 03:28:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,579 | 0 | 03:27:47 |
| Anthropic announces its own chip before 2028? | $100 | 9,594 | 0 | 03:28:06 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,957 | 2 | 03:28:13 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,298 | 0 | 03:27:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,929 | 40 | 03:28:15 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
