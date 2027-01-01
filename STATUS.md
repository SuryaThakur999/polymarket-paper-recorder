# Recorder status

Shift `20270101T0722-53106303897`, updated 2027-01-01 13:07:56 UTC. Paper only, public data, no keys, no orders.

This shift so far: 49,807 events, 6,258 book snapshots, 64 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,186 | 0 | 13:07:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,710 | 2 | 13:07:13 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,153 | 0 | 13:07:49 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,301 | 0 | 13:07:30 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,790 | 0 | 13:07:28 |
| Anthropic announces its own chip before 2028? | $100 | 16,388 | 7 | 13:07:41 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,953 | 17 | 13:07:46 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,697 | 17 | 13:05:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,629 | 21 | 13:07:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
