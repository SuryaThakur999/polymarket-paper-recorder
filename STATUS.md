# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-02 02:29:48 UTC. Paper only, public data, no keys, no orders.

This shift so far: 50,914 events, 5,164 book snapshots, 69 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,450 | 0 | 02:17:11 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,038 | 0 | 02:26:39 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,389 | 2 | 02:27:41 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,342 | 0 | 02:29:48 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,108 | 0 | 02:28:50 |
| Anthropic announces its own chip before 2028? | $100 | 9,318 | 0 | 02:29:40 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,374 | 49 | 02:29:40 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,204 | 0 | 02:29:47 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,691 | 18 | 02:29:48 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
