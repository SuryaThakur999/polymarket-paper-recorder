# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-02 02:59:53 UTC. Paper only, public data, no keys, no orders.

This shift so far: 56,489 events, 5,690 book snapshots, 73 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,790 | 0 | 02:59:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,183 | 0 | 02:59:28 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,582 | 2 | 02:59:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,755 | 0 | 02:59:03 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,264 | 0 | 02:59:37 |
| Anthropic announces its own chip before 2028? | $100 | 9,971 | 0 | 02:59:51 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,000 | 49 | 02:59:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,486 | 0 | 02:59:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,458 | 22 | 02:59:47 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
