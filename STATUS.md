# Recorder status

Shift `20261224T0023-51472491972`, updated 2026-12-24 02:55:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 45,168 events, 2,724 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,396 | 0 | 02:54:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 11,538 | 1 | 02:54:50 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,989 | 0 | 02:54:42 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 886 | 2 | 02:54:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,065 | 0 | 02:55:04 |
| Anthropic announces its own chip before 2028? | $100 | 7,871 | 2 | 02:54:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,261 | 3 | 02:55:02 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 340 | 0 | 02:54:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,822 | 0 | 02:55:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
