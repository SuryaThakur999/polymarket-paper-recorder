# Recorder status

Shift `20270101T1952-53190711737`, updated 2027-01-02 01:38:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 57,949 events, 6,228 book snapshots, 50 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,487 | 0 | 01:36:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,589 | 0 | 01:37:15 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,482 | 2 | 01:37:49 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,720 | 0 | 01:37:50 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,022 | 0 | 01:37:25 |
| Anthropic announces its own chip before 2028? | $100 | 10,456 | 0 | 01:37:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,882 | 41 | 01:37:48 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,800 | 0 | 01:37:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,511 | 7 | 01:37:46 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
