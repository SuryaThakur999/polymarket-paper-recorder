# Recorder status

Shift `20270101T0722-53106309445`, updated 2027-01-01 09:53:27 UTC. Paper only, public data, no keys, no orders.

This shift so far: 20,863 events, 2,750 book snapshots, 42 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,737 | 0 | 09:53:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 638 | 0 | 09:20:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 653 | 0 | 09:53:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 471 | 0 | 09:53:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,062 | 0 | 09:52:53 |
| Anthropic announces its own chip before 2028? | $100 | 6,968 | 4 | 09:53:20 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,905 | 17 | 09:53:22 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,035 | 17 | 09:53:20 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,394 | 4 | 09:53:26 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
