# Recorder status

Shift `20261224T0023-51472491972`, updated 2026-12-24 04:40:23 UTC. Paper only, public data, no keys, no orders.

This shift so far: 70,707 events, 4,614 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,087 | 0 | 04:39:31 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 15,771 | 1 | 04:40:22 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,577 | 0 | 04:40:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,423 | 2 | 04:40:09 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,012 | 0 | 04:39:36 |
| Anthropic announces its own chip before 2028? | $100 | 12,089 | 2 | 04:39:57 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 12,824 | 3 | 04:40:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 627 | 0 | 04:30:38 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,297 | 0 | 04:40:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
