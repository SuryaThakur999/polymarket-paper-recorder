# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 02:56:19 UTC. Paper only, public data, no keys, no orders.

This shift so far: 16,604 events, 1,638 book snapshots, 3 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,653 | 0 | 02:55:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 765 | 0 | 02:55:33 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,955 | 0 | 02:56:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,102 | 0 | 02:56:10 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 777 | 0 | 02:54:36 |
| Anthropic announces its own chip before 2028? | $100 | 4,456 | 0 | 02:56:19 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,988 | 0 | 02:56:18 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 571 | 0 | 02:55:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,337 | 3 | 02:56:14 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
