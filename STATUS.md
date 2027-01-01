# Recorder status

Shift `20270101T1952-53190711737`, updated 2027-01-01 21:07:59 UTC. Paper only, public data, no keys, no orders.

This shift so far: 10,313 events, 1,372 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 593 | 0 | 21:07:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,413 | 0 | 21:07:57 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 225 | 0 | 21:07:32 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 592 | 0 | 21:07:54 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 799 | 0 | 21:07:49 |
| Anthropic announces its own chip before 2028? | $100 | 1,946 | 0 | 21:07:50 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,920 | 0 | 21:07:55 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 778 | 0 | 21:07:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,047 | 4 | 21:07:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
