# Recorder status

Shift `20261212T0815-48951198577`, updated 2026-12-12 12:00:55 UTC. Paper only, public data, no keys, no orders.

This shift so far: 32,304 events, 4,054 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 915 | 0 | 12:00:49 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,210 | 4 | 12:00:26 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,122 | 0 | 12:00:50 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,358 | 0 | 11:58:32 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,754 | 0 | 12:00:50 |
| Anthropic announces its own chip before 2028? | $100 | 3,177 | 0 | 12:00:33 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,442 | 0 | 12:00:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,118 | 0 | 12:00:51 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,208 | 0 | 12:00:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
