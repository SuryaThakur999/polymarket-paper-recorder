# Recorder status

Shift `20261218T1040-50278094991`, updated 2026-12-18 14:11:11 UTC. Paper only, public data, no keys, no orders.

This shift so far: 56,378 events, 3,870 book snapshots, 2 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,368 | 0 | 14:11:03 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,716 | 0 | 14:11:03 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 16,898 | 2 | 14:11:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,211 | 0 | 14:11:09 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,946 | 0 | 14:11:03 |
| Anthropic announces its own chip before 2028? | $100 | 3,184 | 0 | 14:11:03 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,393 | 0 | 14:11:11 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,247 | 0 | 14:11:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,415 | 0 | 14:11:11 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
