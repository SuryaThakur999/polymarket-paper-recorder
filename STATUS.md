# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 11:08:06 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,387 events, 5,140 book snapshots, 31 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,254 | 0 | 11:06:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,904 | 0 | 11:07:57 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,025 | 2 | 11:07:45 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,657 | 0 | 11:07:48 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,411 | 0 | 11:07:57 |
| Anthropic announces its own chip before 2028? | $100 | 5,511 | 2 | 11:08:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 16,169 | 21 | 11:07:47 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,096 | 0 | 11:08:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,362 | 6 | 11:08:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
