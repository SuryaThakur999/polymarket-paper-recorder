# Recorder status

Shift `20270101T1327-53144932673`, updated 2027-01-01 18:58:51 UTC. Paper only, public data, no keys, no orders.

This shift so far: 52,614 events, 5,914 book snapshots, 14 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,821 | 2 | 18:58:39 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,361 | 0 | 18:58:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,151 | 0 | 18:58:50 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,192 | 0 | 18:58:06 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,297 | 0 | 18:58:41 |
| Anthropic announces its own chip before 2028? | $100 | 18,401 | 4 | 18:58:47 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,250 | 0 | 18:58:46 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,620 | 8 | 18:58:40 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,521 | 0 | 18:58:49 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
