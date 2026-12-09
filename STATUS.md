# Recorder status

Shift `20261209T0645-48246245833`, updated 2026-12-09 12:01:18 UTC. Paper only, public data, no keys, no orders.

This shift so far: 46,037 events, 5,806 book snapshots, 30 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,119 | 0 | 12:01:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,007 | 0 | 12:01:15 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,334 | 2 | 12:01:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 12,536 | 18 | 12:01:07 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,302 | 0 | 12:01:07 |
| Anthropic announces its own chip before 2028? | $100 | 5,023 | 4 | 12:01:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,058 | 4 | 12:01:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 9,005 | 2 | 12:00:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,653 | 0 | 12:01:14 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
