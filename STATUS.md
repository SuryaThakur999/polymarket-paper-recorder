# Recorder status

Shift `20261215T0906-49504023560`, updated 2026-12-15 10:06:25 UTC. Paper only, public data, no keys, no orders.

This shift so far: 9,056 events, 1,100 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,764 | 0 | 10:06:25 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 624 | 0 | 10:06:11 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 330 | 0 | 10:05:29 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 359 | 0 | 10:06:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,700 | 0 | 10:06:25 |
| Anthropic announces its own chip before 2028? | $100 | 512 | 1 | 10:06:21 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,918 | 4 | 10:06:25 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 514 | 0 | 10:05:44 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,335 | 0 | 10:06:12 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
