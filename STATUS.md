# Recorder status

Shift `20261221T1048-50783897406`, updated 2026-12-21 12:34:33 UTC. Paper only, public data, no keys, no orders.

This shift so far: 26,482 events, 1,912 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,610 | 0 | 12:34:18 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,866 | 0 | 12:34:19 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,587 | 0 | 12:34:30 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 634 | 0 | 12:34:29 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,353 | 0 | 12:33:21 |
| Anthropic announces its own chip before 2028? | $100 | 1,297 | 4 | 12:30:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,233 | 0 | 12:34:03 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 289 | 0 | 12:33:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,613 | 0 | 12:34:30 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
