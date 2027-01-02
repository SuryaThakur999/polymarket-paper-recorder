# Recorder status

Shift `20270102T1222-53296697424`, updated 2027-01-02 12:53:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 5,730 events, 560 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 60 | 0 | 12:52:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 200 | 0 | 12:48:50 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 49 | 0 | 12:51:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 342 | 0 | 12:52:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 317 | 0 | 12:52:36 |
| Anthropic announces its own chip before 2028? | $100 | 399 | 0 | 12:53:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,913 | 2 | 12:52:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 199 | 0 | 12:52:48 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,251 | 0 | 12:52:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
