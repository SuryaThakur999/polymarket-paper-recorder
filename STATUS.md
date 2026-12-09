# Recorder status

Shift `20261209T0645-48246245833`, updated 2026-12-09 10:46:06 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,054 events, 4,456 book snapshots, 30 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 886 | 0 | 10:42:21 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 777 | 0 | 10:44:42 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,772 | 2 | 10:45:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 12,246 | 18 | 10:46:01 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,380 | 0 | 10:45:49 |
| Anthropic announces its own chip before 2028? | $100 | 4,036 | 4 | 10:46:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,205 | 4 | 10:46:02 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,844 | 2 | 10:46:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,908 | 0 | 10:43:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
