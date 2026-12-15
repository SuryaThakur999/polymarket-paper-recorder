# Recorder status

Shift `20261215T0906-49504023560`, updated 2026-12-15 12:21:51 UTC. Paper only, public data, no keys, no orders.

This shift so far: 31,346 events, 3,594 book snapshots, 68 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,292 | 0 | 12:21:36 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,242 | 0 | 12:21:48 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,498 | 0 | 12:21:29 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 953 | 3 | 12:21:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,443 | 0 | 12:21:46 |
| Anthropic announces its own chip before 2028? | $100 | 2,839 | 1 | 12:21:45 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,717 | 64 | 12:21:51 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,677 | 0 | 12:19:47 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,685 | 0 | 12:21:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
