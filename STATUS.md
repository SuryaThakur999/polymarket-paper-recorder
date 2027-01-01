# Recorder status

Shift `20270101T1951-53190705683`, updated 2027-01-01 23:38:08 UTC. Paper only, public data, no keys, no orders.

This shift so far: 34,336 events, 4,056 book snapshots, 7 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,121 | 0 | 23:36:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,014 | 0 | 23:37:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,948 | 0 | 23:38:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,473 | 0 | 23:37:38 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,325 | 0 | 23:37:06 |
| Anthropic announces its own chip before 2028? | $100 | 5,751 | 0 | 23:37:57 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,443 | 0 | 23:38:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,769 | 0 | 23:38:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,492 | 7 | 23:38:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
