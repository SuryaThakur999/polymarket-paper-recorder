# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 09:52:55 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,108 events, 3,786 book snapshots, 27 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 839 | 0 | 09:52:05 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 954 | 0 | 09:52:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,086 | 0 | 09:52:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,054 | 0 | 09:52:51 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 824 | 0 | 09:51:24 |
| Anthropic announces its own chip before 2028? | $100 | 3,593 | 0 | 09:52:30 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 14,616 | 21 | 09:52:49 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,215 | 0 | 09:52:53 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,927 | 6 | 09:52:54 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
