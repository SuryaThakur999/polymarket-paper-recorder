# Recorder status

Shift `20270101T1952-53190711737`, updated 2027-01-02 00:08:27 UTC. Paper only, public data, no keys, no orders.

This shift so far: 41,133 events, 4,598 book snapshots, 9 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,336 | 0 | 00:08:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,042 | 0 | 00:07:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,272 | 0 | 00:08:26 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,665 | 0 | 00:08:22 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,492 | 0 | 00:08:06 |
| Anthropic announces its own chip before 2028? | $100 | 6,981 | 0 | 00:08:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,468 | 2 | 00:08:25 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,365 | 0 | 00:08:22 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,512 | 7 | 00:08:24 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
