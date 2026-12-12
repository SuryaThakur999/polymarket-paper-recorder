# Recorder status

Shift `20261212T0815-48951198577`, updated 2026-12-12 13:01:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 39,731 events, 5,116 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,351 | 0 | 13:00:53 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,389 | 4 | 12:58:49 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,380 | 0 | 13:01:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,682 | 0 | 13:00:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,114 | 0 | 13:01:02 |
| Anthropic announces its own chip before 2028? | $100 | 4,031 | 0 | 13:00:45 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,929 | 0 | 13:00:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,758 | 0 | 13:00:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,097 | 0 | 13:01:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
