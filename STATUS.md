# Recorder status

Shift `20261209T1055-48286104637`, updated 2026-12-09 12:26:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 7,621 events, 1,678 book snapshots, 3 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 340 | 0 | 12:25:28 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 308 | 0 | 12:25:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 732 | 0 | 12:25:49 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 327 | 1 | 12:24:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,051 | 0 | 12:25:39 |
| Anthropic announces its own chip before 2028? | $100 | 1,323 | 0 | 12:25:43 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,222 | 2 | 12:26:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,380 | 0 | 12:25:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 938 | 0 | 12:26:01 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
