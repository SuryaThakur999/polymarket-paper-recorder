# Recorder status

Shift `20270101T1952-53190711737`, updated 2027-01-01 20:52:56 UTC. Paper only, public data, no keys, no orders.

This shift so far: 8,082 events, 1,102 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 492 | 0 | 20:52:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 948 | 0 | 20:52:11 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 182 | 0 | 20:52:54 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 449 | 0 | 20:52:53 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 628 | 0 | 20:52:00 |
| Anthropic announces its own chip before 2028? | $100 | 1,633 | 0 | 20:52:50 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,389 | 0 | 20:52:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 625 | 0 | 20:52:42 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,736 | 4 | 20:52:39 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
