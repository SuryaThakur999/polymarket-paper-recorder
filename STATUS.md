# Recorder status

Shift `20261225T1120-51776943110`, updated 2026-12-25 15:07:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 69,888 events, 4,066 book snapshots, 36 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 14,060 | 0 | 15:07:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 374 | 0 | 15:04:59 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,964 | 0 | 15:07:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,296 | 0 | 15:06:51 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,233 | 0 | 15:06:17 |
| Anthropic announces its own chip before 2028? | $100 | 20,839 | 0 | 15:07:05 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,260 | 0 | 15:06:52 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,389 | 0 | 15:04:24 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,473 | 36 | 15:07:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
