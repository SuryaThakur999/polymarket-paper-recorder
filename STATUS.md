# Recorder status

Shift `20261210T1735-48606084869`, updated 2026-12-10 22:06:53 UTC. Paper only, public data, no keys, no orders.

This shift so far: 24,990 events, 4,872 book snapshots, 21 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 777 | 0 | 22:05:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 231 | 8 | 22:05:31 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,521 | 8 | 22:06:45 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,190 | 0 | 22:06:33 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,003 | 0 | 22:06:32 |
| Anthropic announces its own chip before 2028? | $100 | 3,171 | 0 | 22:06:30 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,754 | 3 | 22:06:30 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,754 | 2 | 22:06:02 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,589 | 0 | 22:06:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
