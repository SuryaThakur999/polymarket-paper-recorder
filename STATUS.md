# Recorder status

Shift `20261213T0558-49074280997`, updated 2026-12-13 10:29:49 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,763 events, 4,918 book snapshots, 50 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,215 | 0 | 10:29:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,018 | 20 | 10:29:38 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,580 | 12 | 10:29:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,962 | 0 | 10:23:06 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,482 | 0 | 10:29:39 |
| Anthropic announces its own chip before 2028? | $100 | 6,321 | 11 | 10:29:45 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,056 | 3 | 10:29:40 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,426 | 0 | 10:29:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,703 | 4 | 10:29:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
