# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-02 02:44:51 UTC. Paper only, public data, no keys, no orders.

This shift so far: 54,537 events, 5,436 book snapshots, 71 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,689 | 0 | 02:44:46 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,089 | 0 | 02:44:38 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,486 | 2 | 02:44:40 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,569 | 0 | 02:44:47 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,188 | 0 | 02:44:22 |
| Anthropic announces its own chip before 2028? | $100 | 9,622 | 0 | 02:44:48 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,664 | 49 | 02:44:36 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,307 | 0 | 02:44:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,923 | 20 | 02:44:49 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
