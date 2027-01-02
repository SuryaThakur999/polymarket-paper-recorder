# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 07:07:31 UTC. Paper only, public data, no keys, no orders.

This shift so far: 4,766 events, 842 book snapshots, 15 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 115 | 0 | 07:05:38 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 194 | 0 | 07:07:12 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 314 | 0 | 07:07:25 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 115 | 0 | 07:07:16 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 159 | 0 | 07:06:26 |
| Anthropic announces its own chip before 2028? | $100 | 763 | 0 | 07:07:28 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,036 | 15 | 07:07:24 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 524 | 0 | 07:07:28 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 546 | 0 | 07:07:19 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
