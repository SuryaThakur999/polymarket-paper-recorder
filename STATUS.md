# Recorder status

Shift `20261219T1907-50527708360`, updated 2026-12-19 20:23:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 17,519 events, 1,388 book snapshots, 24 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,664 | 0 | 20:23:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,233 | 0 | 20:22:49 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,054 | 0 | 20:22:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 479 | 0 | 20:23:05 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 756 | 0 | 20:22:51 |
| Anthropic announces its own chip before 2028? | $100 | 1,338 | 0 | 20:22:59 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,344 | 0 | 20:23:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,951 | 0 | 20:22:50 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,700 | 24 | 20:23:03 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
