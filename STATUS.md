# Recorder status

Shift `20261216T0912-49761173998`, updated 2026-12-16 10:12:42 UTC. Paper only, public data, no keys, no orders.

This shift so far: 12,207 events, 1,106 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 384 | 0 | 10:12:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,791 | 0 | 10:12:42 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,763 | 4 | 10:12:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,635 | 0 | 10:12:06 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,255 | 4 | 10:12:36 |
| Anthropic announces its own chip before 2028? | $100 | 876 | 0 | 10:12:13 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,364 | 0 | 10:11:50 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,562 | 0 | 10:12:25 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 577 | 0 | 10:12:38 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
