# Recorder status

Shift `20270101T1951-53190705683`, updated 2027-01-01 21:52:50 UTC. Paper only, public data, no keys, no orders.

This shift so far: 15,988 events, 2,184 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,266 | 0 | 21:52:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,187 | 0 | 21:52:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 530 | 0 | 21:52:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 859 | 0 | 21:52:44 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,284 | 0 | 21:52:43 |
| Anthropic announces its own chip before 2028? | $100 | 2,581 | 0 | 21:52:49 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,891 | 0 | 21:52:38 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,123 | 0 | 21:52:16 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,267 | 6 | 21:52:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
