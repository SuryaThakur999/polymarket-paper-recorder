# Recorder status

Shift `20261228T1244-52297601839`, updated 2026-12-28 17:46:34 UTC. Paper only, public data, no keys, no orders.

This shift so far: 77,000 events, 5,436 book snapshots, 56 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,319 | 0 | 17:44:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,176 | 7 | 17:46:26 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,719 | 0 | 17:46:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,366 | 0 | 17:46:11 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,439 | 0 | 17:46:14 |
| Anthropic announces its own chip before 2028? | $100 | 27,250 | 31 | 17:46:32 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,802 | 16 | 17:46:25 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,757 | 0 | 17:46:31 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 12,172 | 2 | 17:46:31 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
