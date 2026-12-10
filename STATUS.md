# Recorder status

Shift `20261210T0851-48508623101`, updated 2026-12-10 14:07:29 UTC. Paper only, public data, no keys, no orders.

This shift so far: 50,488 events, 5,742 book snapshots, 72 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 782 | 0 | 14:06:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 493 | 0 | 14:00:24 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,538 | 30 | 14:06:49 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 13,170 | 4 | 14:07:25 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,964 | 0 | 14:06:45 |
| Anthropic announces its own chip before 2028? | $100 | 3,577 | 0 | 14:06:59 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,791 | 30 | 14:07:29 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 12,110 | 0 | 14:04:50 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,063 | 8 | 14:07:03 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
