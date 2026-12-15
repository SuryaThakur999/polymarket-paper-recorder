# Recorder status

Shift `20261215T0906-49504032783`, updated 2026-12-15 14:51:36 UTC. Paper only, public data, no keys, no orders.

This shift so far: 57,850 events, 6,314 book snapshots, 116 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 12,294 | 0 | 14:51:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,491 | 0 | 14:49:56 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,039 | 0 | 14:51:24 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,422 | 3 | 14:50:39 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,089 | 0 | 14:51:23 |
| Anthropic announces its own chip before 2028? | $100 | 5,520 | 1 | 14:51:13 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,440 | 83 | 14:51:03 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,960 | 0 | 14:38:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,595 | 29 | 14:51:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
