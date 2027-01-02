# Recorder status

Shift `20270102T0333-53242660483`, updated 2027-01-02 07:20:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 23,905 events, 4,082 book snapshots, 45 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 678 | 0 | 07:17:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 712 | 0 | 07:19:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,673 | 0 | 07:19:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,830 | 0 | 07:19:37 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 811 | 0 | 07:19:51 |
| Anthropic announces its own chip before 2028? | $100 | 3,748 | 0 | 07:19:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,797 | 17 | 07:19:45 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,395 | 0 | 07:19:52 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,261 | 28 | 07:20:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
