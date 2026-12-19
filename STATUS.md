# Recorder status

Shift `20261218T2123-50391251267`, updated 2026-12-19 00:39:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,563 events, 3,556 book snapshots, 31 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,033 | 16 | 00:38:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,871 | 0 | 00:39:24 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,459 | 0 | 00:39:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,871 | 0 | 00:39:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,622 | 0 | 00:39:01 |
| Anthropic announces its own chip before 2028? | $100 | 2,987 | 0 | 00:39:25 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,473 | 3 | 00:39:27 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,165 | 0 | 00:39:30 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,082 | 12 | 00:39:24 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
