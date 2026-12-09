# Recorder status

Shift `20261209T0205-48210101490`, updated 2026-12-09 07:20:50 UTC. Paper only, public data, no keys, no orders.

This shift so far: 35,809 events, 5,688 book snapshots, 37 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,385 | 2 | 07:20:37 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 964 | 0 | 07:20:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,986 | 2 | 07:20:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,488 | 8 | 07:20:04 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 11,075 | 0 | 07:20:45 |
| Anthropic announces its own chip before 2028? | $100 | 3,701 | 2 | 07:19:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,920 | 16 | 07:20:45 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,756 | 7 | 07:20:47 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,534 | 0 | 07:20:39 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
