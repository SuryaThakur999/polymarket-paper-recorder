# Recorder status

Shift `20261228T1244-52297601839`, updated 2026-12-28 13:00:31 UTC. Paper only, public data, no keys, no orders.

This shift so far: 3,520 events, 288 book snapshots, 11 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 381 | 0 | 12:59:49 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 52 | 0 | 13:00:09 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 727 | 0 | 13:00:26 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 155 | 0 | 13:00:30 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 39 | 0 | 12:59:48 |
| Anthropic announces its own chip before 2028? | $100 | 1,409 | 1 | 13:00:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 85 | 8 | 13:00:13 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 213 | 0 | 13:00:23 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 459 | 2 | 13:00:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
