# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-01 22:59:15 UTC. Paper only, public data, no keys, no orders.

This shift so far: 12,179 events, 1,370 book snapshots, 3 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 855 | 0 | 22:58:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,053 | 0 | 22:58:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 880 | 0 | 22:59:12 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 225 | 0 | 22:58:39 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 873 | 0 | 22:58:38 |
| Anthropic announces its own chip before 2028? | $100 | 2,119 | 0 | 22:59:13 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,803 | 0 | 22:59:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 923 | 0 | 22:59:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,448 | 3 | 22:59:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
