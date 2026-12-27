# Recorder status

Shift `20261227T1229-52108583638`, updated 2026-12-27 13:00:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 8,787 events, 594 book snapshots, 16 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 897 | 0 | 12:59:58 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 375 | 0 | 13:00:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,417 | 0 | 12:59:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 84 | 0 | 12:59:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 13 | 0 | 12:59:28 |
| Anthropic announces its own chip before 2028? | $100 | 3,224 | 16 | 12:59:55 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 423 | 0 | 13:00:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 538 | 0 | 12:59:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 816 | 0 | 12:59:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
