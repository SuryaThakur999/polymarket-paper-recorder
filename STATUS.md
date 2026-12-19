# Recorder status

Shift `20261219T1027-50476225600`, updated 2026-12-19 12:13:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 22,119 events, 1,924 book snapshots, 16 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,775 | 2 | 12:13:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,948 | 2 | 12:11:31 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,688 | 0 | 12:12:53 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 557 | 2 | 12:12:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,105 | 0 | 12:12:05 |
| Anthropic announces its own chip before 2028? | $100 | 2,793 | 0 | 12:12:33 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,585 | 6 | 12:13:03 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,303 | 4 | 12:12:46 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,365 | 0 | 12:12:45 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
