# Recorder status

Shift `20261222T0724-50999743247`, updated 2026-12-22 12:26:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 91,731 events, 5,456 book snapshots, 69 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,624 | 0 | 12:25:22 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 15,322 | 0 | 12:25:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,188 | 0 | 12:26:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,696 | 42 | 12:25:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 9,733 | 0 | 12:25:54 |
| Anthropic announces its own chip before 2028? | $100 | 12,817 | 7 | 12:25:36 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 18,140 | 0 | 12:25:45 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,049 | 0 | 12:25:23 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,162 | 20 | 12:25:45 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
