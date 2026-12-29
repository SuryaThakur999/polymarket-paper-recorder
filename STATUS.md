# Recorder status

Shift `20261229T0710-52470469054`, updated 2026-12-29 11:27:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 64,279 events, 4,682 book snapshots, 63 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,042 | 0 | 11:26:49 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,003 | 0 | 11:27:03 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,584 | 27 | 11:26:50 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,939 | 0 | 11:27:01 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,022 | 0 | 11:26:59 |
| Anthropic announces its own chip before 2028? | $100 | 19,754 | 3 | 11:26:42 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 16,825 | 0 | 11:27:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 845 | 0 | 11:27:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 14,265 | 33 | 11:26:54 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
