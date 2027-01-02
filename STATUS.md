# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 12:07:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 47,546 events, 6,184 book snapshots, 31 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,409 | 0 | 12:07:09 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,773 | 0 | 12:07:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,217 | 2 | 12:06:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,127 | 0 | 12:07:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,066 | 0 | 12:07:24 |
| Anthropic announces its own chip before 2028? | $100 | 6,437 | 2 | 12:07:20 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 17,281 | 21 | 12:07:18 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,007 | 0 | 12:06:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,229 | 6 | 12:07:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
