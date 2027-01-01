# Recorder status

Shift `20270101T0125-53068869524`, updated 2027-01-01 05:11:41 UTC. Paper only, public data, no keys, no orders.

This shift so far: 43,021 events, 4,038 book snapshots, 9 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,991 | 0 | 05:11:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,974 | 0 | 05:11:33 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,565 | 2 | 05:09:46 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,250 | 0 | 05:11:17 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,405 | 0 | 05:08:42 |
| Anthropic announces its own chip before 2028? | $100 | 10,347 | 0 | 05:11:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,566 | 4 | 05:11:27 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 866 | 0 | 05:07:26 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,057 | 3 | 05:11:38 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
