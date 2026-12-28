# Recorder status

Shift `20261228T1244-52297601839`, updated 2026-12-28 16:16:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 53,300 events, 3,828 book snapshots, 47 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,131 | 0 | 16:15:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,095 | 0 | 16:16:12 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,898 | 0 | 16:16:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,706 | 0 | 16:16:12 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 910 | 0 | 16:15:58 |
| Anthropic announces its own chip before 2028? | $100 | 20,401 | 29 | 16:16:10 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,617 | 16 | 16:15:57 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,414 | 0 | 16:15:29 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,128 | 2 | 16:16:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
