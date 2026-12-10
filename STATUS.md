# Recorder status

Shift `20261209T2330-48431134819`, updated 2026-12-10 00:46:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 7,294 events, 1,368 book snapshots, 9 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,051 | 0 | 00:46:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 135 | 2 | 00:45:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 243 | 7 | 00:42:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 890 | 0 | 00:45:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,603 | 0 | 00:45:49 |
| Anthropic announces its own chip before 2028? | $100 | 963 | 0 | 00:45:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 361 | 0 | 00:45:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,773 | 0 | 00:45:35 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 275 | 0 | 00:44:11 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
