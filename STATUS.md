# Recorder status

Shift `20270101T1341-53146489494`, updated 2027-01-01 18:57:50 UTC. Paper only, public data, no keys, no orders.

This shift so far: 51,183 events, 5,680 book snapshots, 14 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,643 | 2 | 18:57:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,286 | 0 | 18:57:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,080 | 0 | 18:56:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,135 | 0 | 18:57:10 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,169 | 0 | 18:57:32 |
| Anthropic announces its own chip before 2028? | $100 | 18,022 | 4 | 18:57:42 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,089 | 0 | 18:57:49 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,596 | 8 | 18:56:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,163 | 0 | 18:57:48 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
