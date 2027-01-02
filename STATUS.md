# Recorder status

Shift `20270101T1952-53190711737`, updated 2027-01-02 00:53:34 UTC. Paper only, public data, no keys, no orders.

This shift so far: 49,883 events, 5,424 book snapshots, 35 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,453 | 0 | 00:51:34 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,024 | 0 | 00:53:30 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,260 | 2 | 00:53:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,154 | 0 | 00:53:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,765 | 0 | 00:53:30 |
| Anthropic announces its own chip before 2028? | $100 | 8,448 | 0 | 00:53:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,512 | 26 | 00:53:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,772 | 0 | 00:53:34 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,495 | 7 | 00:53:34 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
