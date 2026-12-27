# Recorder status

Shift `20261227T1229-52108583638`, updated 2026-12-27 18:01:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 99,074 events, 6,004 book snapshots, 98 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 15,527 | 0 | 18:00:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,214 | 0 | 18:01:03 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 23,871 | 0 | 18:00:45 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,460 | 7 | 18:00:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,638 | 0 | 18:01:04 |
| Anthropic announces its own chip before 2028? | $100 | 27,580 | 77 | 18:01:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,480 | 0 | 18:01:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,061 | 14 | 18:00:12 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 13,243 | 0 | 18:00:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
