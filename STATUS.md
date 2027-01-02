# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 10:38:02 UTC. Paper only, public data, no keys, no orders.

This shift so far: 36,215 events, 4,598 book snapshots, 29 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,077 | 0 | 10:30:33 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,541 | 0 | 10:38:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,451 | 0 | 10:36:42 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,494 | 0 | 10:38:00 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,092 | 0 | 10:37:46 |
| Anthropic announces its own chip before 2028? | $100 | 4,896 | 2 | 10:38:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,560 | 21 | 10:38:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,701 | 0 | 10:37:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,403 | 6 | 10:38:01 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
