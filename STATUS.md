# Recorder status

Shift `20261215T0906-49504023560`, updated 2026-12-15 14:22:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 53,268 events, 5,788 book snapshots, 102 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,361 | 0 | 14:22:11 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,616 | 0 | 14:22:08 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,547 | 0 | 14:22:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,332 | 3 | 14:21:45 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,440 | 0 | 14:21:34 |
| Anthropic announces its own chip before 2028? | $100 | 4,923 | 1 | 14:22:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,990 | 81 | 14:22:08 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,930 | 0 | 14:21:25 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,129 | 17 | 14:22:12 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
