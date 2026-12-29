# Recorder status

Shift `20261229T1327-52530541586`, updated 2026-12-29 19:13:06 UTC. Paper only, public data, no keys, no orders.

This shift so far: 73,712 events, 6,262 book snapshots, 24 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,872 | 12 | 19:12:46 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 753 | 0 | 19:10:17 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,845 | 9 | 19:12:48 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,759 | 0 | 19:12:54 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,526 | 0 | 19:12:39 |
| Anthropic announces its own chip before 2028? | $100 | 21,930 | 0 | 19:12:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,112 | 0 | 19:12:56 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 953 | 2 | 19:12:33 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,962 | 1 | 19:12:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
