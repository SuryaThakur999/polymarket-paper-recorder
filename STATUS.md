# Recorder status

Shift `20261225T1715-51820260075`, updated 2026-12-25 23:01:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 78,494 events, 6,180 book snapshots, 9 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 13,364 | 0 | 23:00:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 462 | 5 | 22:58:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 16,093 | 0 | 23:00:53 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,793 | 2 | 23:00:58 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,319 | 0 | 23:00:46 |
| Anthropic announces its own chip before 2028? | $100 | 24,446 | 0 | 23:00:57 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,175 | 0 | 23:01:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,202 | 0 | 23:00:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,640 | 2 | 23:01:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
