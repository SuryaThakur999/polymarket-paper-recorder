# Recorder status

Shift `20270101T1341-53146489494`, updated 2027-01-01 17:42:36 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,929 events, 4,326 book snapshots, 9 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,227 | 2 | 17:42:35 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,740 | 0 | 17:42:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,192 | 0 | 17:41:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 812 | 0 | 17:42:26 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,293 | 0 | 17:42:21 |
| Anthropic announces its own chip before 2028? | $100 | 16,234 | 1 | 17:42:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,019 | 0 | 17:42:22 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 794 | 6 | 17:42:31 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,618 | 0 | 17:42:31 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
