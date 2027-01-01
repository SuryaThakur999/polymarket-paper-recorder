# Recorder status

Shift `20270101T0722-53106303897`, updated 2027-01-01 10:53:23 UTC. Paper only, public data, no keys, no orders.

This shift so far: 29,626 events, 3,832 book snapshots, 43 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,783 | 0 | 10:53:09 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,888 | 1 | 10:53:22 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,286 | 0 | 10:52:54 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 733 | 0 | 10:53:07 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,574 | 0 | 10:53:22 |
| Anthropic announces its own chip before 2028? | $100 | 9,398 | 4 | 10:53:21 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,630 | 17 | 10:53:13 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,270 | 17 | 10:53:23 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,064 | 4 | 10:53:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
