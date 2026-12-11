# Recorder status

Shift `20261211T0331-48706429882`, updated 2026-12-11 05:02:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 10,595 events, 1,652 book snapshots, 16 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 959 | 1 | 05:02:04 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 193 | 0 | 05:02:09 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 963 | 0 | 05:02:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 723 | 0 | 05:02:06 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,058 | 0 | 05:02:01 |
| Anthropic announces its own chip before 2028? | $100 | 2,474 | 0 | 05:02:10 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 633 | 0 | 05:01:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,905 | 15 | 05:01:38 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 687 | 0 | 05:01:45 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
